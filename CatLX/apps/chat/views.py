from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from apps.announcements.models import Announcement
from apps.chat.forms import MessageForm
from apps.chat.models import ChatThread, Message


def _ordered_users(user_a, user_b):
    if user_a.id < user_b.id:
        return user_a, user_b
    return user_b, user_a


@login_required
def start_chat(request, announcement_id):
    announcement = get_object_or_404(Announcement, pk=announcement_id)
    user1, user2 = _ordered_users(request.user, announcement.created_by)
    thread, _ = ChatThread.objects.get_or_create(
        announcement=announcement,
        user1=user1,
        user2=user2,
    )
    return redirect('chat_thread', thread_id=thread.id)


@login_required
def thread_list(request):
    threads = ChatThread.objects.filter(Q(user1=request.user) | Q(user2=request.user)).order_by('-created_at')
    return render(request, 'chat/threads.html', {'threads': threads})


@login_required
def thread_detail(request, thread_id):
    thread = get_object_or_404(ChatThread, pk=thread_id)
    if request.user not in (thread.user1, thread.user2):
        return redirect('chat_threads')
    messages = Message.objects.filter(thread=thread).order_by('created_at')
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.thread = thread
            message.sender = request.user
            message.save()
            return redirect('chat_thread', thread_id=thread.id)
    else:
        form = MessageForm()
    return render(request, 'chat/thread_detail.html', {'thread': thread, 'messages': messages, 'form': form})