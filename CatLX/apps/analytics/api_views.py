from django.db.models import Count
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.announcements.models import Announcement


class DistrictAnalyticsView(APIView):
    def get(self, request):
        data = (
            Announcement.objects.values('district', 'category')
            .annotate(count=Count('id'))
            .order_by('district', 'category')
        )
        return Response(list(data))