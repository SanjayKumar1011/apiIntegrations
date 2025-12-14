from django.urls import path
from githubApi import views


urlpatterns = [
    path('repositories/', views.list_repositories, name='list_repositories'),   
    path('issues/<str:owner>/<str:repo>/', views.list_issues, name='list_issues'),
]