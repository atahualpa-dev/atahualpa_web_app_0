from . import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'relaciones_laborales', views.RelacionLaboralViewSet, basename='relaciones_laborales')

urlpatterns = [
    path('', include(router.urls)),
]