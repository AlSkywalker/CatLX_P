from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.announcements.urls')),
    path('', include('apps.accounts.urls')),
    path('comments/', include('apps.comments.urls')),
    path('chat/', include('apps.chat.urls')),
    path('analytics/', include('apps.analytics.urls')),
    path('api/', include('apps.announcements.api_urls')),
    path('api/', include('apps.comments.api_urls')),
    path('api/', include('apps.chat.api_urls')),
    path('api/', include('apps.analytics.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)