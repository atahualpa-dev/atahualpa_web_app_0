from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    path('generar/', views.generar_horarios, name='generar-horario'),
]
