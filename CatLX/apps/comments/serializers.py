from rest_framework import serializers

from apps.comments.models import Comment
from apps.accounts.serializers import UserSerializer


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'announcement', 'author', 'body', 'created_at')