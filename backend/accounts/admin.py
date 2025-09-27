from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import (
    User, Country, LoginAttempts, UserProfile, UserSessions,
    PasswordResetTokens, ResidenceAddress, DeliveryAddress
)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("id", "email_id", "first_name", "last_name", "mobile_number", "is_active", "created_at")
    list_filter = ("is_active", "created_at", "last_login")
    search_fields = ("email_id", "first_name", "last_name", "mobile_number")
    ordering = ("-created_at",)
    
    fieldsets = (
        (None, {"fields": ("email_id", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "mobile_number")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "created_at")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email_id", "first_name", "last_name", "password1", "password2"),
        }),
    )


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ("country_id", "country")
    search_fields = ("country",)


@admin.register(LoginAttempts)
class LoginAttemptsAdmin(admin.ModelAdmin):
    list_display = ("attempt_id", "user", "login_field", "ip_address", "was_successful", "attempt_time")
    list_filter = ("was_successful", "attempt_time")
    search_fields = ("login_field", "ip_address")
    readonly_fields = ("attempt_time",)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("profile_id", "user", "first_name", "last_name", "gender", "country")
    search_fields = ("user__email_id", "first_name", "last_name")
    list_filter = ("gender", "country")


@admin.register(UserSessions)
class UserSessionsAdmin(admin.ModelAdmin):
    list_display = ("session_id", "user", "login_time", "logout_time", "ip_address")
    list_filter = ("login_time", "logout_time")
    search_fields = ("user__email_id", "ip_address")
    readonly_fields = ("login_time",)


@admin.register(PasswordResetTokens)
class PasswordResetTokensAdmin(admin.ModelAdmin):
    list_display = ("token_id", "user", "reset_token", "expires_at", "used")
    list_filter = ("used", "expires_at")
    search_fields = ("user__email_id", "reset_token")
    readonly_fields = ("reset_token",)


@admin.register(ResidenceAddress)
class ResidenceAddressAdmin(admin.ModelAdmin):
    list_display = ("user", "address_line1", "state", "country")
    search_fields = ("user__email_id", "address_line1", "state")
    list_filter = ("country", "state")


@admin.register(DeliveryAddress)
class DeliveryAddressAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "address_line1", "state", "country")
    search_fields = ("user__email_id", "address_line1", "state")
    list_filter = ("country", "state")

# Register your models here.
