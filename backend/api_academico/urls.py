from . import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'relaciones_laborales', views.RelacionLaboralViewSet, basename='relaciones_laborales')
router.register(r'funciones', views.FuncionViewSet, basename='funciones')
router.register(r'especialidades', views.EspecialidadViewSet, basename='especialidades')
router.register(r'docentes', views.DocenteViewSet, basename='docentes')
router.register(r'periodos_lectivos', views.PeriodoLectivoViewSet, basename='periodos_lectivos')
router.register(r'jornadas', views.JornadaViewSet, basename='jornadas')
router.register(r'cursos', views.CursoViewSet, basename='cursos')
router.register(r'grados', views.GradoViewSet, basename='grados')
router.register(r'detalles_grado', views.DetalleGradoViewSet, basename='detalles_grado')
router.register(r'representantes', views.RepresentanteViewSet, basename='representantes')
router.register(r'estudiantes', views.EstudianteViewSet, basename='estudiantes')
router.register(r'asignaturas', views.AsignaturaViewSet, basename='asignaturas')
router.register(r'planes_estudio', views.PlanEstudioViewSet, basename='planes_estudio')
router.register(r'detalles_plan_estudio', views.DetallePlanEstudioViewSet, basename='detalles_plan_estudio')
router.register(r'asistencias', views.AsistenciaViewSet, basename='asistencias')

urlpatterns = [
    path('jornadas/guardar-bloques-horarios/', view= views.guardar_bloques_horarios_jornada, name='guardar-bloques-horarios-jornada'),
    path('', include(router.urls)),
]
