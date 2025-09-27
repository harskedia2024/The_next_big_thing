from rest_framework import serializers
from .models import Brief, BriefAttachment, EventLead


class BriefAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BriefAttachment
        fields = [
            'id', 'file', 'caption'
        ]


class BriefSerializer(serializers.ModelSerializer):
    attachments = BriefAttachmentSerializer(many=True, read_only=True)

    class Meta:
        model = Brief
        fields = [
            'id', 'user', 'event_type', 'honoree_name', 'relationship', 'event_date',
            'location_city', 'location_country', 'budget_min', 'budget_max', 'likes',
            'dislikes', 'constraints', 'additional_notes', 'preference', 'answers',
            'status', 'created_at', 'attachments'
        ]
        read_only_fields = ['user', 'status', 'created_at']


class EventLeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventLead
        fields = [
            'id', 'full_name', 'email', 'phone', 'lead_type', 'event_date',
            'city', 'country', 'budget_max', 'message', 'created_at'
        ]
        read_only_fields = ['created_at']

