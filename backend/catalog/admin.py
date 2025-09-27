from django.contrib import admin
from .models import DIYItem, DIYInterest


@admin.register(DIYItem)
class DIYItemAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "slug", "price", "active")
    list_filter = ("active",)
    search_fields = ("title", "slug")


@admin.register(DIYInterest)
class DIYInterestAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "phone", "created_at")
    search_fields = ("email", "phone")

# Register your models here.
