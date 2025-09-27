from django import forms
from .models import Brief, EventLead


class BriefForm(forms.ModelForm):
    class Meta:
        model = Brief
        fields = [
            'event_type', 'honoree_name', 'relationship', 'event_date',
            'location_city', 'location_country', 'budget_min', 'budget_max',
            'likes', 'dislikes', 'constraints', 'additional_notes', 'preference'
        ]
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'likes': forms.Textarea(attrs={'rows': 3}),
            'dislikes': forms.Textarea(attrs={'rows': 3}),
            'constraints': forms.Textarea(attrs={'rows': 3}),
            'additional_notes': forms.Textarea(attrs={'rows': 3}),
        }


class EventLeadForm(forms.ModelForm):
    class Meta:
        model = EventLead
        fields = [
            'full_name', 'email', 'phone', 'lead_type', 'event_date',
            'city', 'country', 'budget_max', 'message'
        ]
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={'rows': 4}),
        }

