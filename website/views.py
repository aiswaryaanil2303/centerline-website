import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactEnquiryForm
from .models import (
    Certificate,
    Client,
    ProjectGalleryItem,
    Service,
    SiteSettings,
)

logger = logging.getLogger(__name__)


def _base_context() -> dict:
    return {
        "site": SiteSettings.get_solo(),
        "nav_services": Service.objects.filter(is_active=True),
    }


def _send_enquiry_notification(enquiry) -> None:
    """Send an email alert for a newly saved contact enquiry."""
    subject = f"New Website Enquiry from {enquiry.name}"
    if enquiry.service_interest:
        subject = f"[{enquiry.service_interest}] {subject}"

    body = (
        f"Name: {enquiry.name}\n"
        f"Email: {enquiry.email}\n"
        f"Phone: {enquiry.phone or 'N/A'}\n"
        f"Organization: {enquiry.organization or 'N/A'}\n"
        f"Service: {enquiry.service_interest or 'General'}\n\n"
        f"Message:\n{enquiry.message}\n"
    )
    recipient = getattr(settings, "ENQUIRY_NOTIFICATION_EMAIL", "sales@centerline.ae")
    try:
        send_mail(
            subject=subject,
            message=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient],
            fail_silently=False,
        )
    except Exception:
        logger.exception("Failed to send enquiry notification email for enquiry #%s", enquiry.pk)


def _handle_enquiry_post(request, redirect_url: str):
    form = ContactEnquiryForm(request.POST)
    if form.is_valid():
        enquiry = form.save()
        _send_enquiry_notification(enquiry)
        messages.success(
            request,
            "Thank you! Your enquiry has been received. Our team will get back to you shortly.",
        )
        return redirect(redirect_url), form
    return None, form


def home(request):
    enquiry_form = ContactEnquiryForm()
    if request.method == "POST":
        response, enquiry_form = _handle_enquiry_post(request, "/#contact")
        if response is not None:
            return response

    context = {
        **_base_context(),
        "clients": Client.objects.filter(is_active=True, is_featured_on_home=True),
        "services": Service.objects.filter(is_active=True),
        "enquiry_form": enquiry_form,
    }
    return render(request, "home.html", context)


def about(request):
    context = {
        **_base_context(),
        "certificates": Certificate.objects.filter(is_active=True),
        "gallery_items": ProjectGalleryItem.objects.filter(is_active=True, show_on_about=True),
    }
    return render(request, "about.html", context)


def services(request):
    context = {
        **_base_context(),
        "services": Service.objects.filter(is_active=True),
    }
    return render(request, "service.html", context)


def _render_service(request, slug: str, template_name: str):
    service = Service.objects.filter(slug=slug, is_active=True).first()
    gallery_items = (
        service.gallery_items.filter(is_active=True)
        if service
        else ProjectGalleryItem.objects.none()
    )
    context = {
        **_base_context(),
        "service": service,
        "gallery_items": gallery_items,
    }
    return render(request, template_name, context)


def hvac(request):
    return _render_service(request, "hvac", "hvac.html")


def modular_construction(request):
    return _render_service(request, "modular-construction", "modular-construction.html")


def infection_control(request):
    return _render_service(request, "infection-control", "infection-control.html")


def medical_gas(request):
    return _render_service(request, "medical-gas", "medical-gas.html")


def hospital_electrical(request):
    return _render_service(request, "hospital-electrical", "hospital-electrical.html")


def solutions(request):
    context = {
        **_base_context(),
        "services": Service.objects.filter(is_active=True),
    }
    return render(request, "solution.html", context)


def clients(request):
    context = {
        **_base_context(),
        "clients": Client.objects.filter(is_active=True),
    }
    return render(request, "clients.html", context)


def contact(request):
    enquiry_form = ContactEnquiryForm()
    if request.method == "POST":
        response, enquiry_form = _handle_enquiry_post(request, "/contact/")
        if response is not None:
            return response

    context = {
        **_base_context(),
        "enquiry_form": enquiry_form,
    }
    return render(request, "contact.html", context)
