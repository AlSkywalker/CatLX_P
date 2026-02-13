from django.urls import path

from apps.analytics.api_views import DistrictAnalyticsView

urlpatterns = [
    path('analytics/districts/', DistrictAnalyticsView.as_view(), name='analytics_districts'),
]