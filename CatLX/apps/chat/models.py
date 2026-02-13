from django.conf import settings
from django.db import models

from apps.announcements.models import Announcement


class ChatThread(models.Model):
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE, related_name='threads')
    user1 = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='threads_as_user1')
    user2 = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='threads_as_user2')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('announcement', 'user1', 'user2')

    def __str__(self):
        return f"Thread({self.announcement_id}, {self.user1_id}, {self.user2_id})"


class Message(models.Model):
    thread = models.ForeignKey(ChatThread, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message({self.thread_id}, {self.sender_id})"