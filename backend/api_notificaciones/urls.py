from django.urls import path, include
from rest_framework.routers import DefaultRouter
import api_notificaciones.views as views

router = DefaultRouter()
router.register(r'', views.NotificacionViewSet, basename='notificaciones')
urlpatterns = [
    path('obtener-archivo/', views.obtener_archivo, name='obtener_archivo'),
    path('', include(router.urls)),
]