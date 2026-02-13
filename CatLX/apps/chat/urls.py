from django.urls import path

from apps.chat.views import start_chat, thread_detail, thread_list

urlpatterns = [
    path('', thread_list, name='chat_threads'),
    path('start/<int:announcement_id>/', start_chat, name='chat_start'),
    path('thread/<int:thread_id>/', thread_detail, name='chat_thread'),
]