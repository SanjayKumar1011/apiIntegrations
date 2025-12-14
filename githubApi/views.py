from django.shortcuts import render
from django.http import JsonResponse
import requests

from githubApi.services.github_service import GithubService


def list_repositories(request):
    github_service = GithubService()
    try:
        repos = github_service.get_user_repositories()
        return JsonResponse(repos, safe=False)
    except requests.HTTPError as e:
        return JsonResponse({'error': str(e)}, status=500)

def list_issues(request, owner, repo):
    github_service = GithubService()
    try:
        issues = github_service.get_repository_issues(owner, repo)
        return JsonResponse(issues, safe=False)
    except requests.HTTPError as e:
        return JsonResponse({'error': str(e)}, status=500)  

