from django.db.models import Q
from rest_framework import permissions, viewsets

from apps.chat.models import ChatThread, Message
from apps.chat.serializers import ChatThreadSerializer, MessageSerializer


class ChatThreadViewSet(viewsets.ModelViewSet):
    serializer_class = ChatThreadSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ChatThread.objects.filter(Q(user1=self.request.user) | Q(user2=self.request.user)).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save()


class MessageViewSet(viewsets.ModelViewSet):
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        thread_id = self.request.query_params.get('thread')
        queryset = Message.objects.filter(Q(thread__user1=self.request.user) | Q(thread__user2=self.request.user))
        if thread_id:
            queryset = queryset.filter(thread_id=thread_id)
        return queryset.order_by('created_at')

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)
