from django.contrib import admin

from .models import (
    Certificate,
    Client,
    ContactEnquiry,
    ProjectGalleryItem,
    Service,
    SiteSettings,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("company_name", "primary_email", "phone_primary", "updated_at")
    fieldsets = (
        (
            "Company & Hero",
            {
                "fields": (
                    "company_name",
                    "short_name",
                    "established_year",
                    "hero_eyebrow",
                    "hero_title",
                    "hero_description",
                )
            },
        ),
        (
            "About & Copy",
            {
                "fields": (
                    "about_eyebrow",
                    "about_title",
                    "about_summary_1",
                    "about_summary_2",
                    "management_message",
                    "company_history",
                    "certified_scope",
                )
            },
        ),
        (
            "Contact & Social",
            {
                "fields": (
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
                )
            },
        ),
    )


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "slug", "is_active")
    list_display_links = ("title",)
    list_editable = ("order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "slug", "short_description")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("order", "name", "subtitle", "is_featured_on_home", "is_active")
    list_display_links = ("name",)
    list_editable = ("order", "is_featured_on_home", "is_active")
    list_filter = ("is_featured_on_home", "is_active")
    search_fields = ("name", "subtitle")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("order", "standard_code", "certificate_number", "expiry_date", "is_active")
    list_display_links = ("standard_code",)
    list_editable = ("order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("standard_code", "title", "certificate_number")


@admin.register(ProjectGalleryItem)
class ProjectGalleryItemAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "category_label", "service", "show_on_about", "is_active")
    list_display_links = ("title",)
    list_editable = ("order", "show_on_about", "is_active")
    list_filter = ("category_label", "show_on_about", "is_active")
    search_fields = ("title", "category_label")


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "organization", "service_interest", "status", "created_at")
    list_filter = ("status", "service_interest", "created_at")
    list_editable = ("status",)
    search_fields = ("name", "email", "organization", "message")
    readonly_fields = ("created_at",)
