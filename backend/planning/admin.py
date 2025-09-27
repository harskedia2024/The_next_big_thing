from django.contrib import admin
from .models import Brief, BriefAttachment, EventLead


@admin.register(Brief)
class BriefAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "event_type", "preference", "status", "created_at")
    list_filter = ("preference", "status", "event_type")
    search_fields = ("user__username", "event_type", "honoree_name", "relationship")


@admin.register(BriefAttachment)
class BriefAttachmentAdmin(admin.ModelAdmin):
    list_display = ("id", "brief", "caption")


@admin.register(EventLead)
class EventLeadAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "lead_type", "event_date", "city", "created_at")
    list_filter = ("lead_type",)
    search_fields = ("full_name", "email", "phone", "city")

# Register your models here.
