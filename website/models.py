from django.db import models
from django.templatetags.static import static


def resolve_asset_url(file_field, static_path: str = "") -> str:
    """Return uploaded media URL when present, otherwise fall back to a static path."""
    if file_field:
        return file_field.url
    if static_path:
        return static(static_path)
    return ""


class SiteSettings(models.Model):
    """Singleton site-wide configuration, contact details, and company copy."""

    company_name = models.CharField(max_length=200, default="Centerline Technical Services Co. LLC")
    short_name = models.CharField(max_length=100, default="Centerline")
    hero_eyebrow = models.CharField(max_length=150, default="CENTERLINE TECHNICAL SERVICES CO. LLC")
    hero_title = models.CharField(max_length=220, default="Engineering safer, smarter healthcare spaces.")
    hero_description = models.TextField(
        default=(
            "Turnkey healthcare infrastructure for hospitals, clinics, laboratories, "
            "and medical facilities—covering ventilation, modular spaces, infection "
            "control, medical gas units, and electrical power."
        )
    )
    about_eyebrow = models.CharField(max_length=100, default="ABOUT US")
    about_title = models.CharField(max_length=200, default="Turnkey solutions for modern healthcare.")
    about_summary_1 = models.TextField(
        default=(
            "Founded in 2024, Centerline Technical Services Co. LLC delivers end-to-end "
            "infrastructure solutions tailored for hospitals, laboratories, doctors, and patients."
        )
    )
    about_summary_2 = models.TextField(
        default=(
            "We design, develop, supply, install, test, commission, and maintain "
            "integrated systems aligned with healthcare safety and compliance standards."
        )
    )
    established_year = models.CharField(max_length=20, default="2024")
    management_message = models.TextField(blank=True)
    company_history = models.TextField(blank=True)
    certified_scope = models.TextField(blank=True)

    primary_email = models.EmailField(default="sales@centerline.ae")
    direct_email = models.EmailField(default="syedmohd@centerline.ae")
    phone_primary = models.CharField(max_length=50, default="+971 50 520 4975")
    phone_secondary = models.CharField(max_length=50, default="+971 55 310 6547")
    abu_dhabi_area = models.CharField(max_length=150, default="Zahiya Area")
    dubai_area = models.CharField(max_length=150, default="Muteena Area")
    website_url = models.URLField(default="https://www.centerline.ae")
    instagram_handle = models.CharField(max_length=80, default="@centerlin_e")
    instagram_url = models.URLField(
        default="https://www.instagram.com/centerlin_e?igsh=c2h0bmdlNTN5YzV4&utm_source=qr"
    )
    abu_dhabi_maps_url = models.URLField(
        default="https://www.google.com/maps?q=24.49607276916504,54.38163375854492&z=17&hl=en"
    )
    abu_dhabi_maps_embed_url = models.URLField(
        default="https://maps.google.com/maps?q=24.49607276916504,54.38163375854492&z=17&hl=en&output=embed"
    )
    abu_dhabi_coords_label = models.CharField(max_length=80, default="24°29'45.9\"N 54°22'53.9\"E")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self) -> str:
        return self.company_name

    @classmethod
    def get_solo(cls) -> "SiteSettings":
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create()
        return obj


class Service(models.Model):
    """Core healthcare infrastructure service and its technical details."""

    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=160)
    short_description = models.TextField()
    hero_eyebrow = models.CharField(max_length=80, default="OUR SERVICES")
    hero_description = models.TextField(blank=True)
    overview_label = models.CharField(max_length=80, default="What We Do")
    overview_title = models.CharField(max_length=220, blank=True)
    overview_paragraphs = models.JSONField(default=list, blank=True)
    featured_image = models.ImageField(upload_to="services/", blank=True, null=True)
    featured_static_path = models.CharField(max_length=255, blank=True)
    featured_caption = models.CharField(max_length=200, blank=True)
    objectives = models.JSONField(default=list, blank=True)
    capabilities = models.JSONField(default=list, blank=True)
    solutions_summary = models.TextField(blank=True)
    solutions_tags = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.order:02d} - {self.title}"

    @property
    def image_url(self) -> str:
        return resolve_asset_url(self.featured_image, self.featured_static_path)


class Client(models.Model):
    """Healthcare organization or hospital partner displayed on Home & Clients."""

    name = models.CharField(max_length=160)
    subtitle = models.CharField(max_length=160, blank=True)
    logo = models.ImageField(upload_to="clients/", blank=True, null=True)
    logo_static_path = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=1)
    is_featured_on_home = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return self.name

    @property
    def logo_url(self) -> str:
        return resolve_asset_url(self.logo, self.logo_static_path)


class Certificate(models.Model):
    """ISO or accreditation certificate displayed on the About page."""

    standard_code = models.CharField(max_length=80)
    category_badge = models.CharField(max_length=80)
    title = models.CharField(max_length=180)
    certificate_number = models.CharField(max_length=120)
    issued_date = models.CharField(max_length=60)
    expiry_date = models.CharField(max_length=60)
    accreditation = models.CharField(max_length=160, default="IMQ Certification · USCB 5169")
    accent_class = models.CharField(max_length=40, default="iso-9001")
    logo = models.ImageField(upload_to="certificates/logos/", blank=True, null=True)
    logo_static_path = models.CharField(max_length=255, blank=True)
    certificate_image = models.ImageField(upload_to="certificates/docs/", blank=True, null=True)
    certificate_static_path = models.CharField(max_length=255, blank=True)
    pdf_file = models.FileField(upload_to="certificates/pdfs/", blank=True, null=True)
    pdf_static_path = models.CharField(
        max_length=255,
        default="certificates/centerline-ims-iso-certificates.pdf",
        blank=True,
    )
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.standard_code} ({self.certificate_number})"

    @property
    def logo_url(self) -> str:
        return resolve_asset_url(self.logo, self.logo_static_path)

    @property
    def certificate_image_url(self) -> str:
        return resolve_asset_url(self.certificate_image, self.certificate_static_path)

    @property
    def pdf_url(self) -> str:
        return resolve_asset_url(self.pdf_file, self.pdf_static_path)


class ProjectGalleryItem(models.Model):
    """Real project installation photo for About and Service galleries."""

    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="gallery_items",
    )
    category_label = models.CharField(max_length=100)
    title = models.CharField(max_length=180)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    static_path = models.CharField(max_length=255, blank=True)
    alt_text = models.CharField(max_length=220, blank=True)
    show_on_about = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self) -> str:
        return f"{self.category_label}: {self.title}"

    @property
    def image_url(self) -> str:
        return resolve_asset_url(self.image, self.static_path)


class ContactEnquiry(models.Model):
    """Inbound project or quote enquiry submitted from the website."""

    STATUS_CHOICES = [
        ("new", "New"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    organization = models.CharField(max_length=160, blank=True)
    service_interest = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"

    def __str__(self) -> str:
        return f"{self.name} ({self.email}) - {self.get_status_display()}"
