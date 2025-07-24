from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'actividades_complementarias', views.ActividadComplementariaViewSet, basename='actividades_complementarias')

urlpatterns = [
    path('', include(router.urls)),
    path('generar/', views.generar_horarios, name='generar-horario'),
]
