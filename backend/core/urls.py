"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.shortcuts import render
from rest_framework.routers import DefaultRouter
from accounts.views import (
    UserViewSet, CountryViewSet, UserProfileViewSet, LoginAttemptsViewSet,
    UserSessionsViewSet, ResidenceAddressViewSet, DeliveryAddressViewSet,
    AddressViewSet, signup, dashboard
)
from planning.views import BriefViewSet, EventLeadViewSet, start_plan, plan_thanks, event_lead, lead_thanks, wizard_step, wizard_summary, contact, contact_thanks
from catalog.views import DIYItemViewSet, DIYInterestViewSet, catalog_page, catalog_thanks

def health(_request):
    return JsonResponse({'status': 'ok'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: render(request, 'home_minimal.html'), name='home'),
    path('pricing/', lambda request: render(request, 'pricing.html'), name='pricing_page'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('signup/', signup, name='signup'),
    path('dashboard/', dashboard, name='dashboard'),
    path('api/health/', health, name='health'),
    # Template routes
    path('start-plan/', start_plan, name='start_plan'),
    path('wizard/<int:idx>/', wizard_step, name='wizard_step'),
    path('wizard/summary/', wizard_summary, name='wizard_summary'),
    path('catalog/', catalog_page, name='catalog_page'),
    path('catalog/thanks/', catalog_thanks, name='catalog_thanks'),
    path('contact/', contact, name='contact'),
    path('contact/thanks/', contact_thanks, name='contact_thanks'),
    path('plan-thanks/', plan_thanks, name='plan_thanks'),
    path('event-lead/', event_lead, name='event_lead'),
    path('lead-thanks/', lead_thanks, name='lead_thanks'),
    path('api/', include(([
        path('', include(DefaultRouter().urls)),  # placeholder to keep include structure
    ], 'api'))),
]

# Router at bottom to ensure it is instantiated once and registered
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'countries', CountryViewSet, basename='country')
router.register(r'profiles', UserProfileViewSet, basename='profile')
router.register(r'login-attempts', LoginAttemptsViewSet, basename='loginattempt')
router.register(r'sessions', UserSessionsViewSet, basename='session')
router.register(r'residence-addresses', ResidenceAddressViewSet, basename='residenceaddress')
router.register(r'delivery-addresses', DeliveryAddressViewSet, basename='deliveryaddress')
router.register(r'addresses', AddressViewSet, basename='address')  # Legacy
router.register(r'briefs', BriefViewSet, basename='brief')
router.register(r'event-leads', EventLeadViewSet, basename='eventlead')
router.register(r'diy-items', DIYItemViewSet, basename='diyitem')
router.register(r'diy-interests', DIYInterestViewSet, basename='diyinterest')

# Append router URLs
urlpatterns += [
    path('api/', include(router.urls)),
]
