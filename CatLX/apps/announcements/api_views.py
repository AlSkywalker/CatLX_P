from datetime import datetime

from django.db.models import Q
from rest_framework import permissions, viewsets
from rest_framework.parsers import FormParser, MultiPartParser

from apps.announcements.models import Announcement, AnnouncementPhoto
from apps.announcements.serializers import AnnouncementCreateSerializer, AnnouncementSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.created_by == request.user


class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.all().order_by('-created_at')
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return AnnouncementCreateSerializer
        return AnnouncementSerializer

    def get_queryset(self):
        queryset = Announcement.objects.all().order_by('-created_at')
        status = self.request.query_params.get('status', Announcement.STATUS_ACTIVE)
        if status:
            queryset = queryset.filter(status=status)
        keyword = self.request.query_params.get('q')
        category = self.request.query_params.get('category')
        district = self.request.query_params.get('district')
        date_from = self.request.query_params.get('date_from')
        date_to = self.request.query_params.get('date_to')
        if keyword:
            queryset = queryset.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword))
        if category:
            queryset = queryset.filter(category=category)
        if district:
            queryset = queryset.filter(district__iexact=district)
        if date_from:
            try:
                dt_from = datetime.fromisoformat(date_from)
                queryset = queryset.filter(date_time__date__gte=dt_from.date())
            except ValueError:
                pass
        if date_to:
            try:
                dt_to = datetime.fromisoformat(date_to)
                queryset = queryset.filter(date_time__date__lte=dt_to.date())
            except ValueError:
                pass
        return queryset

    def perform_create(self, serializer):
        announcement = serializer.save(created_by=self.request.user)
        for file in self.request.FILES.getlist('photos'):
            AnnouncementPhoto.objects.create(announcement=announcement, image=file)
