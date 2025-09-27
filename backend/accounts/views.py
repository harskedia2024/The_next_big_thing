from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from .models import (
    User, Country, LoginAttempts, UserProfile, UserSessions, 
    PasswordResetTokens, ResidenceAddress, DeliveryAddress
)
from .serializers import (
    UserSerializer, CountrySerializer, LoginAttemptsSerializer, 
    UserProfileSerializer, UserSessionsSerializer, PasswordResetTokensSerializer,
    ResidenceAddressSerializer, DeliveryAddressSerializer, AddressSerializer
)
from planning.models import Brief
from catalog.models import DIYInterest


class CountryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Country.objects.all().order_by('country')
    serializer_class = CountrySerializer


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        """User registration endpoint"""
        data = request.data
        try:
            # Create user
            user = User.objects.create_user(
                email_id=data['email_id'],
                username=data.get('username', data['email_id']),
                password=data['password'],
                first_name=data.get('first_name', ''),
                last_name=data.get('last_name', ''),
                mobile_number=data.get('mobile_number', '')
            )
            
            # Create user profile
            UserProfile.objects.create(
                user=user,
                first_name=data.get('first_name', ''),
                last_name=data.get('last_name', ''),
                country_id=data.get('country_id', 1)  # Default to first country
            )
            
            return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login_user(self, request):
        """User login endpoint with attempt tracking"""
        data = request.data
        email_id = data.get('email_id')
        password = data.get('password')
        ip_address = request.META.get('REMOTE_ADDR', '127.0.0.1')
        
        # Create login attempt record
        attempt = LoginAttempts.objects.create(
            login_field=email_id,
            ip_address=ip_address,
            was_successful=False
        )
        
        try:
            user = authenticate(request, username=email_id, password=password)
            if user and user.is_active:
                login(request, user)
                
                # Update attempt as successful
                attempt.user = user
                attempt.was_successful = True
                attempt.save()
                
                # Create session record
                UserSessions.objects.create(
                    user=user,
                    ip_address=ip_address,
                    device_info=request.META.get('HTTP_USER_AGENT', '')
                )
                
                # Update user's last login
                user.last_login = timezone.now()
                user.save()
                
                return Response({
                    'message': 'Login successful',
                    'user': UserSerializer(user).data
                })
            else:
                return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout_user(self, request):
        """User logout endpoint"""
        # Update the latest session
        latest_session = UserSessions.objects.filter(
            user=request.user, 
            logout_time__isnull=True
        ).order_by('-login_time').first()
        
        if latest_session:
            latest_session.logout_time = timezone.now()
            latest_session.save()
        
        logout(request)
        return Response({'message': 'Logout successful'})


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserProfile.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LoginAttemptsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LoginAttempts.objects.all()
    serializer_class = LoginAttemptsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return LoginAttempts.objects.filter(user=self.request.user)


class UserSessionsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = UserSessions.objects.all()
    serializer_class = UserSessionsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserSessions.objects.filter(user=self.request.user)


class ResidenceAddressViewSet(viewsets.ModelViewSet):
    queryset = ResidenceAddress.objects.all()
    serializer_class = ResidenceAddressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ResidenceAddress.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class DeliveryAddressViewSet(viewsets.ModelViewSet):
    queryset = DeliveryAddress.objects.all()
    serializer_class = DeliveryAddressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DeliveryAddress.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# Legacy AddressViewSet for backward compatibility
class AddressViewSet(viewsets.ModelViewSet):
    queryset = DeliveryAddress.objects.all()
    serializer_class = AddressSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DeliveryAddress.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect(reverse('login'))
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    briefs = Brief.objects.filter(user=request.user).order_by('-created_at')
    interests = DIYInterest.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'dashboard.html', {'briefs': briefs, 'interests': interests})

# Create your views here.
