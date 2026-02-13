from django.urls import path

from apps.announcements.views import (
    home,
    announcement_list,
    announcement_detail,
    create_announcement,
    delete_announcement,
    edit_announcement,
    map_view,
)

urlpatterns = [
    path('', home, name='home'),

    # список объявлений
    path('announcements/', announcement_list, name='announcement_list'),

    # детали
    path('announcements/<int:pk>/', announcement_detail, name='announcement_detail'),

    # CRUD
    path('announcements/create/', create_announcement, name='create_announcement'),
    path('announcements/<int:pk>/edit/', edit_announcement, name='edit_announcement'),
    path('announcements/<int:pk>/delete/', delete_announcement, name='delete_announcement'),

    path('map/', map_view, name='map'),
]
