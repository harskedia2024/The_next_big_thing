from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import (
    User, Country, LoginAttempts, UserProfile, UserSessions, 
    PasswordResetTokens, ResidenceAddress, DeliveryAddress
)


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_id', 'country']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'email_id', 'mobile_number', 'first_name', 'last_name',
            'created_at', 'last_login', 'is_active', 'username'
        ]
        read_only_fields = ['id', 'created_at', 'last_login']


class LoginAttemptsSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginAttempts
        fields = [
            'attempt_id', 'user', 'attempt_time', 'login_field', 
            'ip_address', 'was_successful'
        ]
        read_only_fields = ['attempt_id', 'attempt_time']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    country = CountrySerializer(read_only=True)
    country_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = UserProfile
        fields = [
            'profile_id', 'user', 'first_name', 'last_name', 'gender',
            'date_of_birth', 'age', 'created_at', 'updated_at',
            'house_no', 'address_line1', 'state', 'pin_code', 'country', 'country_id'
        ]
        read_only_fields = ['profile_id', 'user', 'created_at', 'updated_at']


class UserSessionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserSessions
        fields = [
            'session_id', 'user', 'login_time', 'logout_time',
            'device_info', 'ip_address', 'remember_token'
        ]
        read_only_fields = ['session_id', 'login_time']


class PasswordResetTokensSerializer(serializers.ModelSerializer):
    class Meta:
        model = PasswordResetTokens
        fields = ['token_id', 'user', 'reset_token', 'expires_at', 'used']
        read_only_fields = ['token_id', 'reset_token']


class ResidenceAddressSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    country_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = ResidenceAddress
        fields = [
            'user', 'house_no', 'address_line1', 'state', 
            'pin_code', 'country', 'country_id'
        ]
        read_only_fields = ['user']


class DeliveryAddressSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    country_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = DeliveryAddress
        fields = [
            'id', 'user', 'house_no', 'address_line1', 'state',
            'pin_code', 'country', 'country_id'
        ]
        read_only_fields = ['id', 'user']


# Legacy Address serializer for backward compatibility
class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeliveryAddress  # Using DeliveryAddress as the main address model
        fields = ['id', 'house_no', 'address_line1', 'state', 'pin_code', 'country']

