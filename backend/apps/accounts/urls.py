from django.urls import path

from . views import RegisterAPIView, LoginAPIView, ProfileAPIView, ProfileUpdateAPIView

from rest_framework_simplejwt.views import TokenRefreshView


urlpatterns = [
    
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/',ProfileAPIView.as_view(),name='profile'),
    # path('profile/update', ProfileUpdateAPIView.as_view(), name='profile_update')
]
