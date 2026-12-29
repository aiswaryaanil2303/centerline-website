from django import forms

from .models import (
    Certificate,
    Client,
    ContactEnquiry,
    ProjectGalleryItem,
    Service,
    SiteSettings,
)


def _apply_dash_classes(form: forms.ModelForm) -> None:
    """Apply consistent dashboard styling classes to form widgets."""
    for field in form.fields.values():
        widget = field.widget
        if isinstance(widget, forms.CheckboxInput):
            widget.attrs.setdefault("class", "dash-checkbox")
        else:
            existing = widget.attrs.get("class", "")
            widget.attrs["class"] = f"{existing} dash-input".strip()


class ContactEnquiryForm(forms.ModelForm):
    """Validates inbound project and quote enquiries from the website."""

    SERVICE_CHOICES = [
        ("", "Select a service (optional)"),
        ("Healthcare HVAC Systems", "Healthcare HVAC Systems"),
        ("Healthcare Modular Construction", "Healthcare Modular Construction"),
        ("Infection Control Systems", "Infection Control Systems"),
        ("Medical Gas Supply Units (BHU & Pendants)", "Medical Gas Supply Units (BHU & Pendants)"),
        ("Hospital Electrical System", "Hospital Electrical System"),
        ("General Turnkey Enquiry", "General Turnkey Enquiry"),
    ]

    service_interest = forms.ChoiceField(
        choices=SERVICE_CHOICES,
        required=False,
        widget=forms.Select(attrs={"class": "enquiry-input"}),
    )

    class Meta:
        model = ContactEnquiry
        fields = ["name", "email", "phone", "organization", "service_interest", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "enquiry-input", "placeholder": "Your full name *"}),
            "email": forms.EmailInput(attrs={"class": "enquiry-input", "placeholder": "Work email address *"}),
            "phone": forms.TextInput(attrs={"class": "enquiry-input", "placeholder": "Phone / WhatsApp (e.g. +971 50 ...)"}),
            "organization": forms.TextInput(attrs={"class": "enquiry-input", "placeholder": "Hospital / Clinic / Company name"}),
            "message": forms.Textarea(
                attrs={
                    "class": "enquiry-input",
                    "rows": 4,
                    "placeholder": "Tell us about your project requirements, location, or timeline *",
                }
            ),
        }


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["name", "subtitle", "logo", "order", "is_featured_on_home", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_dash_classes(self)


class CertificateForm(forms.ModelForm):
    class Meta:
        model = Certificate
        fields = [
            "standard_code",
            "category_badge",
            "title",
            "certificate_number",
            "issued_date",
            "expiry_date",
            "accreditation",
            "accent_class",
            "logo",
            "certificate_image",
            "pdf_file",
            "order",
            "is_active",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_dash_classes(self)


class ProjectGalleryForm(forms.ModelForm):
    class Meta:
        model = ProjectGalleryItem
        fields = ["service", "category_label", "title", "image", "alt_text", "show_on_about", "order", "is_active"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_dash_classes(self)


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            "title",
            "short_description",
            "hero_description",
            "overview_title",
            "featured_image",
            "featured_caption",
            "solutions_summary",
            "order",
            "is_active",
        ]
        widgets = {
            "short_description": forms.Textarea(attrs={"rows": 3}),
            "hero_description": forms.Textarea(attrs={"rows": 3}),
            "solutions_summary": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_dash_classes(self)


class SiteSettingsForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = [
            "company_name",
            "short_name",
            "established_year",
            "hero_eyebrow",
            "hero_title",
            "hero_description",
            "about_title",
            "about_summary_1",
            "about_summary_2",
            "certified_scope",
            "primary_email",
            "direct_email",
            "phone_primary",
            "phone_secondary",
            "abu_dhabi_area",
            "dubai_area",
            "website_url",
            "instagram_handle",
            "instagram_url",
            "abu_dhabi_maps_url",
            "abu_dhabi_maps_embed_url",
            "abu_dhabi_coords_label",
        ]
        widgets = {
            "hero_description": forms.Textarea(attrs={"rows": 3}),
            "about_summary_1": forms.Textarea(attrs={"rows": 3}),
            "about_summary_2": forms.Textarea(attrs={"rows": 3}),
            "certified_scope": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_dash_classes(self)
