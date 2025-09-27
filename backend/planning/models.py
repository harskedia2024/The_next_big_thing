from django.db import models
from django.contrib.auth import get_user_model
from accounts.models import Country


User = get_user_model()


class Brief(models.Model):
    class Preference(models.TextChoices):
        PLAN_ONLY = 'PLAN_ONLY', 'Plan Only'
        PLAN_AND_ARRANGE = 'PLAN_AND_ARRANGE', 'Plan + Arrange'

    class Status(models.TextChoices):
        NEW = 'NEW', 'New'
        REVIEWING = 'REVIEWING', 'Reviewing'
        QUOTED = 'QUOTED', 'Quoted'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        CLOSED = 'CLOSED', 'Closed'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='briefs')
    event_type = models.CharField(max_length=100)
    honoree_name = models.CharField(max_length=100, blank=True)
    relationship = models.CharField(max_length=100, blank=True)
    event_date = models.DateField(null=True, blank=True)
    location_city = models.CharField(max_length=100, blank=True)
    location_country = models.ForeignKey(Country, on_delete=models.PROTECT, null=True, blank=True)
    budget_min = models.PositiveIntegerField(null=True, blank=True)
    budget_max = models.PositiveIntegerField(null=True, blank=True)
    likes = models.TextField(blank=True)
    dislikes = models.TextField(blank=True)
    constraints = models.TextField(blank=True)
    additional_notes = models.TextField(blank=True)
    preference = models.CharField(max_length=24, choices=Preference.choices)
    answers = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Brief #{self.id} by {self.user} - {self.event_type}"


class BriefAttachment(models.Model):
    brief = models.ForeignKey(Brief, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='brief_attachments/')
    caption = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return f"Attachment {self.id} for Brief {self.brief_id}"


class EventLead(models.Model):
    class LeadType(models.TextChoices):
        WEDDING = 'WEDDING', 'Wedding'
        BIRTHDAY = 'BIRTHDAY', 'Birthday'
        CORPORATE = 'CORPORATE', 'Corporate'
        OTHER = 'OTHER', 'Other'

    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    lead_type = models.CharField(max_length=20, choices=LeadType.choices, default=LeadType.OTHER)
    event_date = models.DateField(null=True, blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.ForeignKey(Country, on_delete=models.PROTECT, null=True, blank=True)
    budget_max = models.PositiveIntegerField(null=True, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Lead #{self.id} {self.lead_type} - {self.full_name}"

# Create your models here.
