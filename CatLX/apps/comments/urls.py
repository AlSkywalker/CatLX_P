from django.urls import path

from apps.comments.views import add_comment

urlpatterns = [
    path('<int:announcement_id>/add/', add_comment, name='add_comment'),
]