
from rest_framework import generics
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer

from rest_framework.permissions import IsAuthenticated
from .serializers import ProfileSerializer, ProfileUpdateSerializer

from .serializers import RegisterSerializer


class RegisterAPIView(generics.CreateAPIView):

    serializer_class = RegisterSerializer

    permission_classes = [AllowAny]


class LoginAPIView(TokenObtainPairView):

    serializer_class = CustomTokenObtainPairSerializer


class ProfileAPIView(generics.RetrieveAPIView):

    serializer_class = ProfileSerializer

    permission_classes = [IsAuthenticated]

    def get_object(self):

        return self.request.user

# class ProfileUpdateAPIView(generics.UpdateAPIView):
#     serializer_class = ProfileUpdateSerializer
#     permission_classes = [IsAuthenticated]
    
#     def get_object(self):
#         return self.request.user
    