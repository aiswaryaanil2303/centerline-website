from django.contrib.auth import get_user_model
from django.core import mail
from django.core.management import call_command
from django.test import Client as TestClient
from django.test import TestCase, override_settings

from .models import Certificate, Client, ContactEnquiry, ProjectGalleryItem, Service, SiteSettings


@override_settings(ALLOWED_HOSTS=["localhost", "127.0.0.1", "testserver"])
class WebsiteBackendTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_site_data")

    def setUp(self):
        self.client = TestClient()

    def test_all_public_routes_return_200_with_seeded_content(self):
        routes = [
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
        for route in routes:
            response = self.client.get(route, HTTP_HOST="localhost")
            self.assertEqual(response.status_code, 200, f"Failed on {route}")

        self.assertEqual(Service.objects.count(), 5)
        self.assertEqual(Client.objects.count(), 9)
        self.assertEqual(Certificate.objects.count(), 3)
        self.assertEqual(ProjectGalleryItem.objects.count(), 23)
        self.assertEqual(SiteSettings.objects.count(), 1)

    def test_about_and_clients_render_dynamic_records(self):
        about_resp = self.client.get("/about/", HTTP_HOST="localhost")
        self.assertContains(about_resp, "ISO 9001:2015")
        self.assertContains(about_resp, "AE.07.100.9001.4777.0089")

        clients_resp = self.client.get("/clients/", HTTP_HOST="localhost")
        self.assertContains(clients_resp, "Emirates Health Services")
        self.assertContains(clients_resp, "Burjeel")

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_contact_enquiry_submission_saves_and_sends_email(self):
        response = self.client.post(
            "/contact/",
            data={
                "name": "Dr. Ayesha",
                "email": "ayesha@hospital.ae",
                "phone": "+971 50 123 4567",
                "organization": "City Care Hospital",
                "service_interest": "Healthcare HVAC Systems",
                "message": "Need HVAC quote for 4 modular operating rooms.",
            },
            HTTP_HOST="localhost",
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactEnquiry.objects.count(), 1)
        enquiry = ContactEnquiry.objects.first()
        self.assertEqual(enquiry.name, "Dr. Ayesha")
        self.assertEqual(enquiry.status, "new")
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Healthcare HVAC Systems", mail.outbox[0].subject)
        self.assertContains(response, "Your enquiry has been received")

    def test_contact_enquiry_requires_name_email_message(self):
        response = self.client.post(
            "/contact/",
            data={"name": "", "email": "not-an-email", "message": ""},
            HTTP_HOST="localhost",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactEnquiry.objects.count(), 0)

    def test_admin_login_page_accessible(self):
        response = self.client.get("/admin/login/", HTTP_HOST="localhost")
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_staff_login_and_supports_crud(self):
        anon_resp = self.client.get("/dashboard/", HTTP_HOST="localhost")
        self.assertEqual(anon_resp.status_code, 302)
        self.assertIn("/dashboard/login/", anon_resp["Location"])

        User = get_user_model()
        User.objects.create_superuser(username="dashadmin", email="admin@centerline.ae", password="secret12345")
        login_resp = self.client.post(
            "/dashboard/login/",
            data={"username": "dashadmin", "password": "secret12345"},
            HTTP_HOST="localhost",
            follow=True,
        )
        self.assertEqual(login_resp.status_code, 200)
        self.assertContains(login_resp, "Centerline Website Overview")

        for route in (
            "/dashboard/enquiries/",
            "/dashboard/clients/",
            "/dashboard/certificates/",
            "/dashboard/gallery/",
            "/dashboard/services/",
            "/dashboard/settings/",
        ):
            r = self.client.get(route, HTTP_HOST="localhost")
            self.assertEqual(r.status_code, 200, f"Failed on {route}")

        # Add a client via dashboard
        add_client = self.client.post(
            "/dashboard/clients/",
            data={"name": "Cleveland Clinic Abu Dhabi", "subtitle": "Healthcare Partner", "order": 10, "is_featured_on_home": "on", "is_active": "on"},
            HTTP_HOST="localhost",
            follow=True,
        )
        self.assertEqual(add_client.status_code, 200)
        self.assertTrue(Client.objects.filter(name="Cleveland Clinic Abu Dhabi").exists())
