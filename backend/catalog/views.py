from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import render, redirect
from django.urls import reverse
from .models import DIYItem, DIYInterest
from .serializers import DIYItemSerializer, DIYInterestSerializer


class DIYItemViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DIYItem.objects.filter(active=True).order_by('title')
    serializer_class = DIYItemSerializer
    permission_classes = [AllowAny]


class DIYInterestViewSet(viewsets.ModelViewSet):
    queryset = DIYInterest.objects.all().order_by('-created_at')
    serializer_class = DIYInterestSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user if self.request.user.is_authenticated else None)


# Template-based catalog and interest form
def catalog_page(request):
    items = DIYItem.objects.filter(active=True).order_by('title')
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        selected_ids = request.POST.getlist('items')
        interest = DIYInterest.objects.create(
            user=request.user if request.user.is_authenticated else None,
            email=email or (request.user.email if request.user.is_authenticated else ''),
            phone=phone,
            message=request.POST.get('message', '').strip(),
        )
        if selected_ids:
            interest.items.set(DIYItem.objects.filter(id__in=selected_ids))
        return redirect(reverse('catalog_thanks'))
    return render(request, 'catalog/catalog.html', {'items': items})


def catalog_thanks(_request):
    return render(_request, 'catalog/thanks.html')

# Create your views here.
