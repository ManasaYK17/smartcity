from rest_framework import generics, permissions
from .serializers import RegisterSerializer, UserSerializer
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from .serializers import AuthorityCreateSerializer, PoliceCreateSerializer
from rest_framework import status
from .permissions import IsAdmin

class RegisterView(generics.CreateAPIView):
    queryset = get_user_model().objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_object(self):
        return self.request.user


class AdminCreateAuthorityView(generics.CreateAPIView):
    serializer_class = AuthorityCreateSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdmin]


class AdminCreatePoliceView(generics.CreateAPIView):
    serializer_class = PoliceCreateSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdmin]

    def create(self, request, *args, **kwargs):
        # Optionally accept jurisdiction info via payload and create PoliceStation separately
        resp = super().create(request, *args, **kwargs)
        return resp
