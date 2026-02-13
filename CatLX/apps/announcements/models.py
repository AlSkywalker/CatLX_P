from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def validate_image_size(image):
    max_size_mb = 5
    if image.size > max_size_mb * 1024 * 1024:
        raise ValidationError(f'Image too large (max {max_size_mb}MB).')


def announcement_photo_path(instance, filename):
    return f"announcements/{instance.announcement_id}/{filename}"


class Announcement(models.Model):
    CATEGORY_LOST = 'lost'
    CATEGORY_FOUND = 'found'
    CATEGORY_ADOPTION = 'adoption'

    STATUS_ACTIVE = 'active'
    STATUS_RESOLVED = 'resolved'

    CATEGORY_CHOICES = [
        (CATEGORY_LOST, 'Lost'),
        (CATEGORY_FOUND, 'Found'),
        (CATEGORY_ADOPTION, 'Adoption'),
    ]

    STATUS_CHOICES = [
        (STATUS_ACTIVE, 'Active'),
        (STATUS_RESOLVED, 'Resolved'),
    ]

    title = models.CharField(max_length=140)
    description = models.TextField()
    category = models.CharField(max_length=16, choices=CATEGORY_CHOICES)
    date_time = models.DateTimeField()
    address = models.CharField(max_length=255)
    map_lat = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    map_lng = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    district = models.CharField(max_length=120, blank=True)
    contact_phone = models.CharField(max_length=32, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='announcements')
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.category})"


class AnnouncementPhoto(models.Model):
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to=announcement_photo_path, validators=[validate_image_size])
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo({self.announcement_id})"