from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser

class RelacionLaboralSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.RelacionLaboral
        fields = ['id', 'nombre']

class FuncionSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Funcion
        fields = ['id', 'nombre']

class EspecialidadSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Especialidad
        fields = ['id', 'nombre']

class DocenteSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Docente
        fields = ['id', 'cedula', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno', 'correo_electronico', 'telefono']

class PeriodoLectivoSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.PeriodoLectivo
        fields = ['id', 'nombre', 'inicio', 'finalizacion', 'en_curso']

class JornadaSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Jornada
        fields = ['id', 'nombre', 'hora_inicio', 'hora_finalizacion']

class CursoSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Curso
        fields = ['id', 'nombre', 'subnivel']

class GradoSimpleSerializer(serializers.ModelSerializer):
    docente = DocenteSimpleSerializer()
    curso = CursoSimpleSerializer()
    periodo_lectivo = PeriodoLectivoSimpleSerializer()
    jornada = JornadaSimpleSerializer()
    
    class Meta:
        model = academico_models.Grado
        fields = ['id', 'paralelo', 'docente', 'curso', 'periodo_lectivo', 'jornada', 'nro_estudiantes']

class DetalleGradoSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetalleGrado
        fields = ['id', 'aprobado']

class RepresentanteSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Representante
        fields = ['id', 'cedula', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno', 'telefono', 'correo_electronico']

class EstudianteSimpleSerializer(serializers.ModelSerializer):
    representante = RepresentanteSimpleSerializer()
    class Meta:
        model = academico_models.Estudiante
        fields = ['id', 'cedula', 'primer_nombre', 'apellido_paterno', 'apellido_materno', 'correo_electronico', 'telefono',  'fecha_nacimiento', 'representante']


class AsignaturaSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Asignatura
        fields = ['id', 'nombre', 'es_optativa', 'es_tecnica']

class PlanEstudioSimpleSerializer(serializers.ModelSerializer):
    curso = CursoSimpleSerializer()
    
    class Meta:
        model = academico_models.PlanEstudio
        fields = ['id', 'curso', 'periodos_pedagogicos_requeridos', 'periodos_acompanamiento', 'periodos_asignaturas_optativas', 'periodos_bachillerato_tecnico']

class DetallePlanEstudioSimpleSerializer(serializers.ModelSerializer):
    asignatura = AsignaturaSimpleSerializer()
    
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = ['id', 'asignatura', 'nro_periodos']