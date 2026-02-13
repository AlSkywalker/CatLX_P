from rest_framework import permissions, viewsets

from apps.comments.models import Comment
from apps.comments.serializers import CommentSerializer


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        announcement_id = self.request.query_params.get('announcement')
        queryset = Comment.objects.all().order_by('created_at')
        if announcement_id:
            queryset = queryset.filter(announcement_id=announcement_id)
        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)