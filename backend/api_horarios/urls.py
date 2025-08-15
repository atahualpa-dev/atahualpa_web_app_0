from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'actividades_complementarias', views.ActividadComplementariaViewSet, basename='actividades_complementarias')
router.register(r'bloques-horarios', views.BloqueHorarioViewSet, basename='bloques-horarios')

urlpatterns = [
    path('generar/', views.generar_horarios, name='generar-horario'),
    path('exists-horario-distributivo/', views.exists_horario_distributivo, name='exists-horario-distributivo'),
    path('guardar-horario/', views.GuardarHorariosView.as_view(), name='guardar-horario'),
    path('borrar-horario/<int:periodo_lectivo_id>/', views.borrar_horarios, name='borrar-horario'),
    path('horario-actual/', views.get_horario_actual, name='horario-actual'),
    path('bloques-horarios/all', views.BloquesHorariosView.as_view(), name='bloques-horarios'),
    path('horario-docente/', views.horario_docente, name='horario-docente'),
    path('bloques-horarios/por-grado/', views.get_bloques_horarios_by_grado, name='bloques-horarios-por-grado'),
    path('', include(router.urls)),
]
