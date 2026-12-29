from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    CertificateForm,
    ClientForm,
    ProjectGalleryForm,
    ServiceForm,
    SiteSettingsForm,
)
from .models import (
    Certificate,
    Client,
    ContactEnquiry,
    ProjectGalleryItem,
    Service,
    SiteSettings,
)


def dashboard_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("dashboard_overview")

    error = ""
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect(request.GET.get("next") or "dashboard_overview")
        error = "Invalid username or password, or account does not have staff access."

    return render(request, "dashboard/login.html", {"error": error})


@require_POST
def dashboard_logout(request):
    logout(request)
    return redirect("dashboard_login")


@staff_member_required(login_url="/dashboard/login/")
def dashboard_overview(request):
    context = {
        "active_tab": "overview",
        "stats": {
            "enquiries_total": ContactEnquiry.objects.count(),
            "enquiries_new": ContactEnquiry.objects.filter(status="new").count(),
            "clients": Client.objects.filter(is_active=True).count(),
            "services": Service.objects.filter(is_active=True).count(),
            "certificates": Certificate.objects.filter(is_active=True).count(),
            "gallery": ProjectGalleryItem.objects.filter(is_active=True).count(),
        },
        "recent_enquiries": ContactEnquiry.objects.all()[:8],
        "status_choices": ContactEnquiry.STATUS_CHOICES,
    }
    return render(request, "dashboard/overview.html", context)


@staff_member_required(login_url="/dashboard/login/")
def dashboard_enquiries(request):
    if request.method == "POST":
        action = request.POST.get("action")
        enquiry = get_object_or_404(ContactEnquiry, pk=request.POST.get("enquiry_id"))
        if action == "status":
            new_status = request.POST.get("status")
            if new_status in dict(ContactEnquiry.STATUS_CHOICES):
                enquiry.status = new_status
                enquiry.save(update_fields=["status"])
                messages.success(request, f"Updated enquiry from {enquiry.name} to {enquiry.get_status_display()}.")
        elif action == "delete":
            enquiry.delete()
            messages.success(request, "Enquiry deleted.")
        return redirect(request.POST.get("next") or "dashboard_enquiries")

    status_filter = request.GET.get("status", "")
    enquiries = ContactEnquiry.objects.all()
    if status_filter in dict(ContactEnquiry.STATUS_CHOICES):
        enquiries = enquiries.filter(status=status_filter)

    return render(
        request,
        "dashboard/enquiries.html",
        {
            "active_tab": "enquiries",
            "enquiries": enquiries,
            "status_filter": status_filter,
            "status_choices": ContactEnquiry.STATUS_CHOICES,
        },
    )


def _crud_list_page(request, *, model, form_cls, active_tab: str, template_name: str, item_label: str):
    edit_id = request.GET.get("edit")
    editing_obj = get_object_or_404(model, pk=edit_id) if edit_id else None

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "delete":
            obj = get_object_or_404(model, pk=request.POST.get("item_id"))
            obj.delete()
            messages.success(request, f"{item_label} deleted.")
            return redirect(request.path)

        target_id = request.POST.get("item_id")
        instance = get_object_or_404(model, pk=target_id) if target_id else None
        form = form_cls(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, f"{item_label} saved successfully.")
            return redirect(request.path)
    else:
        form = form_cls(instance=editing_obj)

    return render(
        request,
        template_name,
        {
            "active_tab": active_tab,
            "items": model.objects.all(),
            "form": form,
            "editing_obj": editing_obj,
        },
    )


@staff_member_required(login_url="/dashboard/login/")
def dashboard_clients(request):
    return _crud_list_page(
        request,
        model=Client,
        form_cls=ClientForm,
        active_tab="clients",
        template_name="dashboard/clients.html",
        item_label="Client",
    )


@staff_member_required(login_url="/dashboard/login/")
def dashboard_certificates(request):
    return _crud_list_page(
        request,
        model=Certificate,
        form_cls=CertificateForm,
        active_tab="certificates",
        template_name="dashboard/certificates.html",
        item_label="Certificate",
    )


@staff_member_required(login_url="/dashboard/login/")
def dashboard_gallery(request):
    return _crud_list_page(
        request,
        model=ProjectGalleryItem,
        form_cls=ProjectGalleryForm,
        active_tab="gallery",
        template_name="dashboard/gallery.html",
        item_label="Gallery item",
    )


@staff_member_required(login_url="/dashboard/login/")
def dashboard_services(request):
    edit_id = request.GET.get("edit")
    services = Service.objects.all()
    editing_obj = get_object_or_404(Service, pk=edit_id) if edit_id else services.first()

    if request.method == "POST":
        instance = get_object_or_404(Service, pk=request.POST.get("item_id"))
        form = ServiceForm(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, f"Service '{instance.title}' updated.")
            return redirect(f"{request.path}?edit={instance.pk}")
    else:
        form = ServiceForm(instance=editing_obj) if editing_obj else None

    return render(
        request,
        "dashboard/services.html",
        {
            "active_tab": "services",
            "items": services,
            "form": form,
            "editing_obj": editing_obj,
        },
    )


@staff_member_required(login_url="/dashboard/login/")
def dashboard_settings(request):
    site = SiteSettings.get_solo()
    if request.method == "POST":
        form = SiteSettingsForm(request.POST, instance=site)
        if form.is_valid():
            form.save()
            messages.success(request, "Site settings updated.")
            return redirect("dashboard_settings")
    else:
        form = SiteSettingsForm(instance=site)

    return render(
        request,
        "dashboard/settings.html",
        {
            "active_tab": "settings",
            "form": form,
            "site": site,
        },
    )
