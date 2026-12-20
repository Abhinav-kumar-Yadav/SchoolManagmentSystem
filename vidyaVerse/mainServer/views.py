import json

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_protect,csrf_exempt
from django.views.decorators.http import require_http_methods, require_POST
from rest_framework import status
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication

from .serializers import UserRegistrationSerializer


@csrf_exempt
@require_http_methods(["GET", "POST"])
def user_login(request):
    if request.method == "GET":
        return JsonResponse({"csrfToken": get_token(request)})

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse(
            {"detail": "Request body must be valid JSON."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    if not isinstance(data, dict):
        return JsonResponse(
            {"detail": "Request body must be a JSON object."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    username = data.get("username")
    password = data.get("password")
    if not isinstance(username, str) or not isinstance(password, str):
        return JsonResponse(
            {"detail": "Username and password are required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse(
            {"detail": "Invalid username or password."},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    login(request, user)
    return JsonResponse(
        {
            "id": user.pk,
            "username": user.username,
            "groups": list(user.groups.values_list("name", flat=True)),
        }
    )


@csrf_protect
@require_POST
def user_logout(request):
    logout(request)
    return JsonResponse({"detail": "Logged out successfully."})


@api_view(["POST"])
@authentication_classes([SessionAuthentication])
@permission_classes([IsAuthenticated])
def user_register(request):
    if not request.user.groups.filter(name="genralManagment").exists():
        return Response(
            {"detail": "Only General Management can register users."},
            status=status.HTTP_403_FORBIDDEN,
        )

    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response(
            {
                "id": user.pk,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "role": serializer.validated_data["role"],
            },
            status=status.HTTP_201_CREATED,
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
