from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser

class RelacionLaboralExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.RelacionLaboral
        fields = ['id', 'nombre', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class FuncionExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Funcion
        fields = ['id', 'nombre', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class EspecialidadExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Especialidad
        fields = ['id', 'nombre', 'activo']

    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class DocenteExtraSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Docente
        fields = ['id', 'cedula', 'primer_nombre', 'apellido_paterno', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula

class PeriodoLectivoExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.PeriodoLectivo
        fields = ['id', 'nombre', 'en_curso', 'eliminado']
    def get_nombre(self, obj):
        if obj.eliminado:
            return obj.nombre.split('_')[1]
        return obj.nombre

class JornadaExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Jornada
        fields = ['id', 'nombre', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class CursoExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Curso
        fields = ['id', 'nombre', 'subnivel', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class GradoExtraSimpleSerializer(serializers.ModelSerializer):
    curso = CursoExtraSimpleSerializer()
    class Meta:
        model = academico_models.Grado
        fields = ['id', 'paralelo', 'curso', 'activo']

class DetalleGradoExtraSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetalleGrado
        fields = ['id', 'aprobado']

class RepresentanteExtraSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Representante
        fields = ['id', 'cedula', 'primer_nombre', 'apellido_paterno', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula

class EstudianteExtraSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Estudiante
        fields = ['id', 'cedula', 'primer_nombre', 'apellido_paterno', 'representante', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula

class AsignaturaExtraSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Asignatura
        fields = ['id', 'nombre', 'es_optativa', 'es_tecnica', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class PlanEstudioExtraSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.PlanEstudio
        fields = ['id', 'curso', 'periodos_pedagogicos_requeridos', 'periodos_acompanamiento', 'periodos_asignaturas_optativas', 'periodos_bachillerato_tecnico', 'activo']

class DetallePlanEstudioSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = ['id', 'asignatura', 'nro_periodos']