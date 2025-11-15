from django.urls import path
from basicAPi.views import getOrPostAPost, getAPostById

urlpatterns = [
    path('posts/', getOrPostAPost, name='post-list'),
    path('posts/<int:post_id>/', getAPostById, name='post-detail'),
]
