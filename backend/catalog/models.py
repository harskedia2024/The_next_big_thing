from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class DIYItem(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    short_description = models.TextField(blank=True)
    price = models.PositiveIntegerField(null=True, blank=True)
    active = models.BooleanField(default=True)
    image = models.ImageField(upload_to='diy_items/', null=True, blank=True)

    def __str__(self) -> str:
        return self.title


class DIYInterest(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    items = models.ManyToManyField(DIYItem, related_name='interests', blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Interest #{self.id} by {self.email}"

# Create your models here.
