import requests
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

BASE_URL = "https://jsonplaceholder.typicode.com/posts/"


@api_view(['GET', 'POST'])
def getOrPostAPost(request):
    if request.method == 'GET':
        return get_posts(request)
    return create_post(request)


def get_posts(request):
    try:
        response = requests.get(BASE_URL)
        response.raise_for_status()
        return Response(response.json(), status=status.HTTP_200_OK)
    except requests.exceptions.RequestException as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def create_post(request):
    try:
        response = requests.post(BASE_URL, json=request.data)
        response.raise_for_status()
        return Response(response.json(), status=status.HTTP_201_CREATED)
    except requests.exceptions.RequestException as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET', 'PUT', 'DELETE'])
def getAPostById(request, post_id):
    if request.method == 'GET':
        return get_post_by_id(request, post_id)
    if request.method == 'PUT':
        return update_post(request, post_id)
    return delete_post(request, post_id)


def get_post_by_id(request, post_id):
    try:
        response = requests.get(f"{BASE_URL}{post_id}")
        response.raise_for_status()
        return Response(response.json(), status=status.HTTP_200_OK)
    except requests.exceptions.RequestException as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def update_post(request, post_id):
    try:
        response = requests.put(f"{BASE_URL}{post_id}", json=request.data)
        response.raise_for_status()
        return Response(response.json(), status=status.HTTP_200_OK)
    except requests.exceptions.RequestException as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def delete_post(request, post_id):
    try:
        response = requests.delete(f"{BASE_URL}{post_id}")
        response.raise_for_status()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except requests.exceptions.RequestException as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
