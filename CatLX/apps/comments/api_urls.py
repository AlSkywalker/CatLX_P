from rest_framework.routers import DefaultRouter

from apps.comments.api_views import CommentViewSet

router = DefaultRouter()
router.register('comments', CommentViewSet, basename='comment')

urlpatterns = router.urls