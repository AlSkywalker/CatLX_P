from rest_framework.routers import DefaultRouter

from apps.chat.api_views import ChatThreadViewSet, MessageViewSet

router = DefaultRouter()
router.register('threads', ChatThreadViewSet, basename='thread')
router.register('messages', MessageViewSet, basename='message')

urlpatterns = router.urls