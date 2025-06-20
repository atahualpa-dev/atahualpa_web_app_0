from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser

class RelacionLaboralSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.RelacionLaboral
        fields = '__all__'
    
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.RelacionLaboral.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La relación laboral ya existe.'})
        return attrs
    
class FuncionSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Funcion
        fields = '__all__'

class EspecialidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Especialidad
        fields = '__all__'
        
class DocenteSerializer(serializers.ModelSerializer):
    usuario = serializers.PrimaryKeyRelatedField(queryset=CustomUser.objects.all())
    relacion_laboral = serializers.PrimaryKeyRelatedField(queryset=academico_models.RelacionLaboral.objects.all())
    funciones = serializers.PrimaryKeyRelatedField(queryset=academico_models.Funcion.objects.all(), many=True, required=False)
    especialidades = serializers.PrimaryKeyRelatedField(queryset=academico_models.Especialidad.objects.all(), many=True, required=False)
    class Meta:
        model = academico_models.Docente
        fields = '__all__'

class PeriodoLectivoSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.PeriodoLectivo
        fields = '__all__'

class JornadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Jornada
        fields = '__all__'

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Curso
        fields = '__all__'

class GradoSerializer(serializers.ModelSerializer):
    docente = serializers.PrimaryKeyRelatedField(queryset=academico_models.Docente.objects.all(), required=False)
    curso = serializers.PrimaryKeyRelatedField(queryset=academico_models.Curso.objects.all())
    periodo_lectivo = serializers.PrimaryKeyRelatedField(queryset=academico_models.PeriodoLectivo.objects.all())
    jornada = serializers.PrimaryKeyRelatedField(queryset=academico_models.Jornada.objects.all())
    estudiantes = serializers.PrimaryKeyRelatedField(queryset=academico_models.Estudiante.objects.all(), many=True, required=False)
    class Meta:
        model = academico_models.Grado
        fields = '__all__'

class DetalleGradoSerializer(serializers.ModelSerializer):
    grado = serializers.PrimaryKeyRelatedField(queryset=academico_models.Grado.objects.all())
    estudiante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Estudiante.objects.all())
    class Meta:
        model = academico_models.DetalleGrado
        fields = '__all__'
        
class RepresentanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Representante
        fields = '__all__'

class EstudianteSerializer(serializers.ModelSerializer):
    representante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Representante.objects.all())
    class Meta:
        model = academico_models.Estudiante
        fields = '__all__'
        
class AsignaturaSerializer(serializers.ModelSerializer):
    especialidad = serializers.PrimaryKeyRelatedField(queryset=academico_models.Especialidad.objects.all())
    class Meta:
        model = academico_models.Asignatura
        fields = '__all__'
        
class PlanEstudioSerializer(serializers.ModelSerializer):
    curso = serializers.PrimaryKeyRelatedField(queryset= academico_models.Curso.objects.all())
    #Pendiente de cambio, trabajar de forma distinta
    asignaturas = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.all(), many=True)
    class Meta:
        model = academico_models.PlanEstudio
        fields = '__all__'
        
class DetallePlanEstudioSerializer(serializers.ModelSerializer):
    plan_estudio = serializers.PrimaryKeyRelatedField(queryset=academico_models.PlanEstudio.objects.all())
    asignatura = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.all())
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = '__all__'

