from rest_framework import serializers

from apps.chat.models import ChatThread, Message
from apps.accounts.serializers import UserSerializer


class ChatThreadSerializer(serializers.ModelSerializer):
    user1 = UserSerializer(read_only=True)
    user2 = UserSerializer(read_only=True)

    class Meta:
        model = ChatThread
        fields = ('id', 'announcement', 'user1', 'user2', 'created_at')


class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)

    class Meta:
        model = Message
        fields = ('id', 'thread', 'sender', 'body', 'created_at')