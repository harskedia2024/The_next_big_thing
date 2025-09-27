from rest_framework import serializers
from .models import DIYItem, DIYInterest


class DIYItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DIYItem
        fields = ['id', 'title', 'slug', 'short_description', 'price', 'active', 'image']


class DIYInterestSerializer(serializers.ModelSerializer):
    items = serializers.PrimaryKeyRelatedField(many=True, queryset=DIYItem.objects.all())

    class Meta:
        model = DIYInterest
        fields = ['id', 'user', 'email', 'phone', 'items', 'message', 'created_at']
        read_only_fields = ['user', 'created_at']

