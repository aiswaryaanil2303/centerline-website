"""Export the Django frontend into a static cPanel-ready bundle."""

from __future__ import annotations

import os
import re
import shutil
import zipfile
from pathlib import Path

import django
from django.contrib.staticfiles.finders import find
from django.test import Client

BASE_DIR = Path(__file__).resolve().parent
DIST_DIR = BASE_DIR / "cpanel_dist"
ZIP_PATH = BASE_DIR / "centerline_cpanel_frontend.zip"

ROUTES = [
    "/",
    "/about/",
    "/services/",
    "/services/hvac/",
    "/services/modular-construction/",
    "/services/infection-control/",
    "/services/medical-gas/",
    "/services/hospital-electrical/",
    "/solutions/",
    "/clients/",
    "/contact/",
]

HTACCESS_CONTENT = """Options -Indexes
DirectoryIndex index.html

<IfModule mod_rewrite.c>
RewriteEngine On

# Allow cPanel AutoSSL / Let's Encrypt verification
RewriteCond %{REQUEST_URI} ^/\\.well-known/ [NC]
RewriteRule ^ - [L]

# Enforce HTTPS and redirect non-www to www
RewriteCond %{HTTP_HOST} !^www\\. [NC,OR]
RewriteCond %{HTTPS} !=on
RewriteCond %{HTTP_HOST} ^(?:www\\.)?(.+)$ [NC]
RewriteRule ^ https://www.%1%{REQUEST_URI} [R=301,L,NE]
</IfModule>

<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType text/html "access plus 1 hour"
ExpiresByType text/css "access plus 7 days"
ExpiresByType application/javascript "access plus 7 days"
ExpiresByType image/jpeg "access plus 30 days"
ExpiresByType image/png "access plus 30 days"
ExpiresByType image/webp "access plus 30 days"
ExpiresByType video/mp4 "access plus 30 days"
ExpiresByType application/pdf "access plus 7 days"
</IfModule>
"""


def build_cpanel_bundle() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    # Force DEBUG=True so {% static %} emits unhashed /static/... paths matching copied files.
    os.environ["DEBUG"] = "True"
    django.setup()

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir(parents=True)

    client = Client()
    static_refs: set[str] = set()
    internal_hrefs: set[str] = set()

    for route in ROUTES:
        response = client.get(route, HTTP_HOST="localhost")
        if response.status_code != 200:
            raise RuntimeError(f"Route {route} returned HTTP {response.status_code}")

        html = response.content.decode("utf-8")
        rel_dir = route.strip("/")
        out_dir = DIST_DIR / rel_dir if rel_dir else DIST_DIR
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(html, encoding="utf-8")

        static_refs.update(re.findall(r'/static/([^"\'\s)>]+)', html))
        for href in re.findall(r'href="(/[^"]*)"', html):
            if not href.startswith("/static/"):
                internal_hrefs.add(href.split("#")[0])

    # Copy only referenced static assets to keep the cPanel upload lightweight.
    missing_assets: list[str] = []
    for rel_asset in sorted(static_refs):
        src = find(rel_asset)
        if not src:
            missing_assets.append(rel_asset)
            continue
        dest = DIST_DIR / "static" / rel_asset
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)

    if missing_assets:
        raise FileNotFoundError(f"Missing static assets: {missing_assets}")

    # Verify every internal page link resolves to an exported index.html.
    missing_routes: list[str] = []
    for href in sorted(internal_hrefs):
        clean = href.strip("/")
        expected = (DIST_DIR / clean / "index.html") if clean else (DIST_DIR / "index.html")
        if not expected.exists():
            missing_routes.append(href)

    if missing_routes:
        raise FileNotFoundError(f"Broken internal links in export: {missing_routes}")

    (DIST_DIR / ".htaccess").write_text(HTACCESS_CONTENT, encoding="utf-8")

    if ZIP_PATH.exists():
        ZIP_PATH.unlink()

    file_count = 0
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(DIST_DIR.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(DIST_DIR))
                file_count += 1

    size_mb = ZIP_PATH.stat().st_size / (1024 * 1024)
    print(f"Exported {len(ROUTES)} pages and {len(static_refs)} static assets.")
    print(f"Created {ZIP_PATH.name} ({file_count} files, {size_mb:.2f} MB).")


if __name__ == "__main__":
    build_cpanel_bundle()
