from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser

class RelacionLaboralSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.RelacionLaboral
        fields = ['id', 'nombre', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class FuncionSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Funcion
        fields = ['id', 'nombre', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class EspecialidadSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Especialidad
        fields = ['id', 'nombre', 'activo']

    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class DocenteSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    correo_electronico = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Docente
        fields = ['id', 'cedula', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno', 'correo_electronico', 'telefono', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula
    def get_correo_electronico(self, obj):
        if not obj.activo:
            return obj.correo_electronico.split('_')[1]
        return obj.correo_electronico

class PeriodoLectivoSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.PeriodoLectivo
        fields = ['id', 'nombre', 'inicio', 'finalizacion', 'en_curso', 'eliminado']
    def get_nombre(self, obj):
        if obj.eliminado:
            return obj.nombre.split('_')[1]
        return obj.nombre

class JornadaSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Jornada
        fields = ['id', 'nombre', 'hora_inicio', 'hora_fin', 'activo', 'categoria']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class CursoSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Curso
        fields = ['id', 'nombre', 'subnivel', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class GradoSimpleSerializer(serializers.ModelSerializer):
    docente = DocenteSimpleSerializer()
    curso = CursoSimpleSerializer()
    periodo_lectivo = PeriodoLectivoSimpleSerializer()
    jornada = JornadaSimpleSerializer()
    
    class Meta:
        model = academico_models.Grado
        fields = ['id', 'paralelo', 'docente', 'curso', 'periodo_lectivo', 'jornada', 'nro_estudiantes', 'activo']

class DetalleGradoSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetalleGrado
        fields = ['id', 'aprobado']

class RepresentanteSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    correo_electronico = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Representante
        fields = ['id', 'cedula', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno', 'telefono', 'correo_electronico', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula
    def get_correo_electronico(self, obj):
        if not obj.activo:
            return obj.correo_electronico.split('_')[1]
        return obj.correo_electronico

class EstudianteSimpleSerializer(serializers.ModelSerializer):
    cedula = serializers.SerializerMethodField()
    correo_electronico = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Estudiante
        fields = ['id', 'cedula', 'primer_nombre', 'apellido_paterno', 'apellido_materno', 'correo_electronico', 'telefono',  'fecha_nacimiento', 'representante', 'activo']
    def get_cedula(self, obj):
        if not obj.activo:
            return obj.cedula.split('_')[1]
        return obj.cedula
    def get_correo_electronico(self, obj):
        if not obj.activo:
            return obj.correo_electronico.split('_')[1]
        return obj.correo_electronico

class AsignaturaSimpleSerializer(serializers.ModelSerializer):
    nombre = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Asignatura
        fields = ['id', 'nombre', 'es_optativa', 'es_tecnica', 'activo']
    def get_nombre(self, obj):
        if not obj.activo:
            return obj.nombre.split('_')[1]
        return obj.nombre

class PlanEstudioSimpleSerializer(serializers.ModelSerializer):
    curso = CursoSimpleSerializer()
    
    class Meta:
        model = academico_models.PlanEstudio
        fields = ['id', 'curso', 'periodos_pedagogicos_requeridos', 'periodos_acompanamiento', 'periodos_asignaturas_optativas', 'periodos_bachillerato_tecnico', 'activo']

class DetallePlanEstudioSimpleSerializer(serializers.ModelSerializer):
    asignatura = AsignaturaSimpleSerializer()
    
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = ['id', 'asignatura', 'nro_periodos']