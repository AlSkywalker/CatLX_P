from datetime import datetime

from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from apps.announcements.forms import AnnouncementForm
from apps.announcements.models import Announcement, AnnouncementPhoto
from apps.comments.forms import CommentForm
from apps.comments.models import Comment


def _apply_filters(queryset, params):
    keyword = params.get('q')
    category = params.get('category')
    district = params.get('district')
    date_from = params.get('date_from')
    date_to = params.get('date_to')

    if keyword:
        queryset = queryset.filter(
            Q(title__icontains=keyword) |
            Q(description__icontains=keyword)
        )

    if category:
        queryset = queryset.filter(category=category)

    if district:
        queryset = queryset.filter(district__iexact=district)

    if date_from:
        try:
            dt_from = datetime.fromisoformat(date_from)
            queryset = queryset.filter(date_time__date__gte=dt_from.date())
        except ValueError:
            pass

    if date_to:
        try:
            dt_to = datetime.fromisoformat(date_to)
            queryset = queryset.filter(date_time__date__lte=dt_to.date())
        except ValueError:
            pass

    return queryset


# 🔹 НАСТОЯЩАЯ ГЛАВНАЯ СТРАНИЦА
def home(request):
    from apps.announcements.models import Announcement

    lost = Announcement.objects.filter(category='lost').count()
    found = Announcement.objects.filter(category='found').count()
    adoption = Announcement.objects.filter(category='adoption').count()

    return render(request, 'home.html', {
        'lost': lost,
        'found': found,
        'adoption': adoption,
    })



# 🔹 СПИСОК ОБЪЯВЛЕНИЙ (бывший home)
def announcement_list(request):
    announcements = Announcement.objects.filter(
        status=Announcement.STATUS_ACTIVE
    ).order_by('-created_at')

    announcements = _apply_filters(announcements, request.GET)

    return render(
        request,
        'announcements/announcement_list.html',
        {'announcements': announcements}
    )


def announcement_detail(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)
    comments = Comment.objects.filter(
        announcement=announcement
    ).order_by('created_at')

    comment_form = CommentForm()

    return render(
        request,
        'announcements/detail.html',
        {
            'announcement': announcement,
            'comments': comments,
            'comment_form': comment_form
        },
    )


@login_required
def create_announcement(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST, request.FILES)
        if form.is_valid():
            announcement = form.save(created_by=request.user)

            for file in request.FILES.getlist('photos'):
                AnnouncementPhoto.objects.create(
                    announcement=announcement,
                    image=file
                )

            return redirect('announcement_detail', pk=announcement.pk)
    else:
        form = AnnouncementForm(
            initial={'date_time': timezone.now()}
        )

    return render(
        request,
        'announcements/create.html',
        {'form': form}
    )


@login_required
def edit_announcement(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if announcement.created_by != request.user:
        return redirect('announcement_detail', pk=announcement.pk)

    if request.method == 'POST':
        form = AnnouncementForm(
            request.POST,
            request.FILES,
            instance=announcement
        )

        if form.is_valid():
            form.save(created_by=request.user)

            for file in request.FILES.getlist('photos'):
                AnnouncementPhoto.objects.create(
                    announcement=announcement,
                    image=file
                )

            return redirect('announcement_detail', pk=announcement.pk)
    else:
        form = AnnouncementForm(instance=announcement)

    return render(
        request,
        'announcements/edit.html',
        {'form': form, 'announcement': announcement}
    )


@login_required
def delete_announcement(request, pk):
    announcement = get_object_or_404(Announcement, pk=pk)

    if announcement.created_by != request.user:
        return redirect('announcement_detail', pk=announcement.pk)

    if request.method == 'POST':
        announcement.delete()
        return redirect('announcement_list')

    return render(
        request,
        'announcements/delete.html',
        {'announcement': announcement}
    )


def map_view(request):
    return render(request, 'announcements/map.html')
