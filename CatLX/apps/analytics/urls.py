from django.urls import path

from apps.analytics.views import analytics_page

urlpatterns = [
    path('', analytics_page, name='analytics'),
]