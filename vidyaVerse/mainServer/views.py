from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_protect
from rest_framework import status
from rest_framework.authentication import SessionAuthentication
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .serializers import UserRegistrationSerializer


@csrf_protect
@api_view(["GET", "POST"])
@authentication_classes([SessionAuthentication])
@permission_classes([AllowAny])
def user_login(request):
    if request.method == "GET":
        return Response({"csrfToken": get_token(request._request)})

    username = request.data.get("username")
    password = request.data.get("password")
    if not isinstance(username, str) or not username.strip():
        return Response(
            {"detail": "Username is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    if not isinstance(password, str) or not password:
        return Response(
            {"detail": "Password is required."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(request._request, username=username, password=password)
    if user is None:
        return Response(
            {"detail": "Invalid username or password."},
            status=status.HTTP_401_UNAUTHORIZED,
        )

    login(request._request, user)
    return Response(
        {
            "id": user.pk,
            "username": user.username,
            "groups": list(user.groups.values_list("name", flat=True)),
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
@authentication_classes([SessionAuthentication])
@permission_classes([IsAuthenticated])
def user_logout(request):
    logout(request._request)
    return Response(
        {"detail": "Logged out successfully."},
        status=status.HTTP_200_OK,
    )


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
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = serializer.save()
    except IntegrityError:
        return Response(
            {"detail": "A user with these details already exists."},
            status=status.HTTP_409_CONFLICT,
        )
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
