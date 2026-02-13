from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect

from apps.announcements.models import Announcement
from apps.comments.forms import CommentForm


@login_required
def add_comment(request, announcement_id):
    announcement = get_object_or_404(Announcement, pk=announcement_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.announcement = announcement
            comment.author = request.user
            comment.save()
    return redirect('announcement_detail', pk=announcement.pk)