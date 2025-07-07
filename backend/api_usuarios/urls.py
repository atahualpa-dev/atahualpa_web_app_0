from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView)


router = DefaultRouter()
router.register(r'', views.UserViewSet)

urlpatterns = [
    path('auth/login/', views.CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('auth/logout/', views.LogoutView.as_view(), name='logout'),
    path('auth/password-confirmation/', views.ConfirmPasswordView.as_view(), name='confirm-password'),  
    path('groups/', views.groups, name='groups'),
    path('', include(router.urls)),
]
