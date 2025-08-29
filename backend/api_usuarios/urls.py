from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView)


router = DefaultRouter()
router.register(r'', views.UserViewSet, basename='users')
router.register(r'user-profile', views.ProfileUserViewSet, basename='profile')

urlpatterns = [
    path('auth/login/', views.CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('auth/logout/', views.LogoutView.as_view(), name='logout'),
    path('auth/password-confirmation/', views.ConfirmPasswordView.as_view(), name='confirm-password'),  
    path('groups/', views.groups, name='groups'),
    path('solicitudes-recuperacion-cuenta/', views.SolicitudRecuperacionView.as_view(), name='solicitudes-recuperacion'),
    path('solicitudes-recuperacion-cuenta/<int:pk>', views.DeleteSolicitudRecuperacionView.as_view(), name='solicitudes-recuperacion-borrar'),
    path('aprobar-solicitud-recuperacion-cuenta/', views.AprobarSolicitudRecuperacionView.as_view(), name='aprobar-solicitud'),
    path('restablecer-contrasena/', views.RestablecerPasswordView.as_view(), name='restablecer-contrasena'),
    path('solicitudes-recuperacion-cuenta/count', views.count_solicitudes_recuperacion, name='count-solicitudes-recuperacion'),
    path('', include(router.urls)),
]
