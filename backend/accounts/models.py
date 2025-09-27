from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
import uuid


# Custom User model based on ERD schema
class User(AbstractUser):
    """Custom User model matching the ERD schema"""
    email_id = models.EmailField(unique=True, null=False, blank=False, verbose_name="Email ID")
    mobile_number = models.CharField(max_length=20, unique=True, null=True, blank=True, verbose_name="Mobile Number")
    password_hash = models.CharField(max_length=200, null=False, blank=False, verbose_name="Password Hash")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")
    last_login = models.DateTimeField(null=True, blank=True, verbose_name="Last Login")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    
    # Override username to use email_id as primary identifier
    USERNAME_FIELD = 'email_id'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.email_id} ({self.first_name} {self.last_name})"


class Country(models.Model):
    """Country lookup table"""
    country_id = models.AutoField(primary_key=True, verbose_name="Country ID")
    country = models.CharField(max_length=255, unique=True, verbose_name="Country Name", default="Unknown")
    
    class Meta:
        db_table = 'country'
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'
    
    def __str__(self):
        return self.country


class LoginAttempts(models.Model):
    """Login attempts tracking table"""
    attempt_id = models.AutoField(primary_key=True, verbose_name="Attempt ID")
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='login_attempts', verbose_name="User")
    attempt_time = models.DateTimeField(auto_now_add=True, verbose_name="Attempt Time")
    login_field = models.CharField(max_length=255, verbose_name="Login Field")
    ip_address = models.GenericIPAddressField(verbose_name="IP Address")
    was_successful = models.BooleanField(default=False, verbose_name="Was Successful")
    
    class Meta:
        db_table = 'login_attempts'
        verbose_name = 'Login Attempt'
        verbose_name_plural = 'Login Attempts'
    
    def __str__(self):
        return f"Login attempt by {self.login_field} at {self.attempt_time}"


class UserProfile(models.Model):
    """Extended user profile information"""
    class Gender(models.TextChoices):
        MALE = 'MALE', 'Male'
        FEMALE = 'FEMALE', 'Female'
        NON_BINARY = 'NON_BINARY', 'Non-binary'
        PREFER_NOT_TO_SAY = 'PREFER_NOT_TO_SAY', 'Prefer not to say'
    
    profile_id = models.AutoField(primary_key=True, verbose_name="Profile ID")
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name="User")
    first_name = models.CharField(max_length=100, verbose_name="First Name", default="")
    last_name = models.CharField(max_length=100, verbose_name="Last Name", default="")
    gender = models.CharField(max_length=32, choices=Gender.choices, blank=True, verbose_name="Gender")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Date of Birth")
    age = models.IntegerField(null=True, blank=True, verbose_name="Age")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated At")
    house_no = models.CharField(max_length=20, blank=True, verbose_name="House Number")
    address_line1 = models.CharField(max_length=100, verbose_name="Address Line 1", default="")
    state = models.CharField(max_length=100, blank=True, verbose_name="State")
    pin_code = models.CharField(max_length=20, blank=True, verbose_name="Pin Code")
    country = models.ForeignKey(Country, on_delete=models.PROTECT, verbose_name="Country", null=True, blank=True)
    
    class Meta:
        db_table = 'user_profile'
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} Profile"


class UserSessions(models.Model):
    """User session management table"""
    session_id = models.AutoField(primary_key=True, verbose_name="Session ID")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions', verbose_name="User")
    login_time = models.DateTimeField(auto_now_add=True, verbose_name="Login Time")
    logout_time = models.DateTimeField(null=True, blank=True, verbose_name="Logout Time")
    device_info = models.CharField(max_length=255, blank=True, verbose_name="Device Info")
    ip_address = models.GenericIPAddressField(verbose_name="IP Address")
    remember_token = models.CharField(max_length=200, blank=True, verbose_name="Remember Token")
    
    class Meta:
        db_table = 'user_sessions'
        verbose_name = 'User Session'
        verbose_name_plural = 'User Sessions'
    
    def __str__(self):
        return f"Session {self.session_id} for {self.user.email_id}"


class PasswordResetTokens(models.Model):
    """Password reset tokens table"""
    token_id = models.AutoField(primary_key=True, verbose_name="Token ID")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='password_reset_tokens', verbose_name="User")
    reset_token = models.CharField(max_length=255, unique=True, verbose_name="Reset Token")
    expires_at = models.DateTimeField(verbose_name="Expires At")
    used = models.BooleanField(default=False, verbose_name="Used")
    
    class Meta:
        db_table = 'password_reset_tokens'
        verbose_name = 'Password Reset Token'
        verbose_name_plural = 'Password Reset Tokens'
    
    def __str__(self):
        return f"Reset token for {self.user.email_id}"
    
    def is_expired(self):
        return timezone.now() > self.expires_at


class ResidenceAddress(models.Model):
    """User residence address table"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True, related_name='residence_address', verbose_name="User")
    house_no = models.CharField(max_length=20, blank=True, verbose_name="House Number")
    address_line1 = models.CharField(max_length=100, verbose_name="Address Line 1", default="")
    state = models.CharField(max_length=100, blank=True, verbose_name="State")
    pin_code = models.CharField(max_length=20, blank=True, verbose_name="Pin Code")
    country = models.ForeignKey(Country, on_delete=models.PROTECT, verbose_name="Country", null=True, blank=True)
    
    class Meta:
        db_table = 'residence_address'
        verbose_name = 'Residence Address'
        verbose_name_plural = 'Residence Addresses'
    
    def __str__(self):
        return f"Residence address for {self.user.email_id}"


class DeliveryAddress(models.Model):
    """User delivery address table"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='delivery_addresses', verbose_name="User")
    house_no = models.CharField(max_length=20, blank=True, verbose_name="House Number")
    address_line1 = models.CharField(max_length=100, verbose_name="Address Line 1", default="")
    state = models.CharField(max_length=100, blank=True, verbose_name="State")
    pin_code = models.CharField(max_length=20, blank=True, verbose_name="Pin Code")
    country = models.ForeignKey(Country, on_delete=models.PROTECT, verbose_name="Country", null=True, blank=True)
    
    class Meta:
        db_table = 'delivery_address'
        verbose_name = 'Delivery Address'
        verbose_name_plural = 'Delivery Addresses'
    
    def __str__(self):
        return f"Delivery address for {self.user.email_id}"

# Create your models here.
