
from django.urls import path
from . import views
from . import api_views

urlpatterns = [
    # Existing Django Website URLs
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),

    # Authentication API URLs
    path('api/register/', api_views.RegisterAPIView.as_view(), name='api_register'),
    path('api/login/', api_views.LoginAPIView.as_view(), name='api_login'),
    path('api/token/refresh/', api_views.TokenRefreshAPIView.as_view(), name='api_token_refresh'),
    path('api/profile/', api_views.ProfileAPIView.as_view(), name='api_profile'),
    path('api/logout/', api_views.LogoutAPIView.as_view(), name='api_logout'),
]
