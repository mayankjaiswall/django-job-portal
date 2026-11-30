
from rest_framework import generics
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer

from .serializers import RegisterSerializer


class RegisterAPIView(generics.CreateAPIView):

    serializer_class = RegisterSerializer

    permission_classes = [AllowAny]


class LoginAPIView(TokenObtainPairView):

    serializer_class = CustomTokenObtainPairSerializer
