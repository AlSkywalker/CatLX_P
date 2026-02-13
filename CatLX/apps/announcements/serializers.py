from rest_framework import serializers

from apps.announcements.models import Announcement, AnnouncementPhoto
from apps.accounts.serializers import UserSerializer


class AnnouncementPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnnouncementPhoto
        fields = ('id', 'image', 'uploaded_at')


class AnnouncementSerializer(serializers.ModelSerializer):
    photos = AnnouncementPhotoSerializer(many=True, read_only=True)
    created_by = UserSerializer(read_only=True)

    class Meta:
        model = Announcement
        fields = (
            'id',
            'title',
            'description',
            'category',
            'date_time',
            'address',
            'map_lat',
            'map_lng',
            'district',
            'contact_phone',
            'created_by',
            'status',
            'created_at',
            'photos',
        )


class AnnouncementCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = (
            'title',
            'description',
            'category',
            'date_time',
            'address',
            'map_lat',
            'map_lng',
            'district',
            'contact_phone',
            'status',
        )