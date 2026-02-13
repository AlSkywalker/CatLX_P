from django import forms

from apps.announcements.models import Announcement, AnnouncementPhoto


class AnnouncementForm(forms.ModelForm):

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
        widgets = {
            'date_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def save(self, commit=True, created_by=None):
        announcement = super().save(commit=False)
        if created_by is not None:
            announcement.created_by = created_by
        if commit:
            announcement.save()
        return announcement
