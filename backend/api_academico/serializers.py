from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser
from . import simple_serializers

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
        
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.Funcion.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La función ya existe.'})
        return attrs

class EspecialidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Especialidad
        fields = '__all__'
    
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.Especialidad.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La especialidad ya existe.'})
        return attrs

class DocenteSerializer(serializers.ModelSerializer):
    #PUT Y PATCH
    usuario = serializers.PrimaryKeyRelatedField(queryset=CustomUser.objects.all(), write_only=True)
    relacion_laboral = serializers.PrimaryKeyRelatedField(queryset=academico_models.RelacionLaboral.objects.filter(
        activo=True), write_only=True
    )
    funciones = serializers.PrimaryKeyRelatedField(queryset=academico_models.Funcion.objects.filter(activo=True)
        , many=True, required=False, write_only=True
    )
    especialidades = serializers.PrimaryKeyRelatedField(queryset=academico_models.Especialidad.objects.filter(activo=True)
        , many=True, required=False, write_only=True
    )
    #CAMPOS DE LECTURA
    relacion_laboral_detalle = serializers.SerializerMethodField()
    funciones_detalle = serializers.SerializerMethodField()
    especialidades_detalle = serializers.SerializerMethodField()
    class Meta:
        model = academico_models.Docente
        fields = '__all__'
    def validate(self, attrs):
        cedula = attrs.get('cedula')
        qs = academico_models.Docente.objects.filter(cedula=cedula, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El docente con este nro de cédula ya existe.'})
        return attrs
    def create(self, validated_data):
        funciones = validated_data.pop('funciones', [])
        especialidades = validated_data.pop('especialidades', [])
        docente = super().create(validated_data)
        docente.funciones.set(funciones)
        docente.especialidades.set(especialidades)
        return docente
    def update(self, instance, validated_data):
        funciones = validated_data.pop('funciones', None)
        especialidades = validated_data.pop('especialidades', None)
        instance = super().update(instance, validated_data)
        if funciones is not None:
            instance.funciones.set(funciones)
        if especialidades is not None:
            instance.especialidades.set(especialidades)
        return instance
    
    def get_relacion_laboral_detalle(self, instance):
        if instance.relacion_laboral and instance.relacion_laboral.activo:
            return simple_serializers.RelacionLaboralSimpleSerializer(instance.relacion_laboral).data
        else:
            return None
    def get_funciones_detalle(self, instance):
        funciones_activas = instance.funciones.filter(activo=True)
        return simple_serializers.FuncionSimpleSerializer(funciones_activas, many=True).data
    def get_especialidades_detalle(self, instance):
        especialidades_activas = instance.especialidades.filter(activo=True)
        return simple_serializers.EspecialidadSimpleSerializer(especialidades_activas, many=True).data

class PeriodoLectivoSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.PeriodoLectivo
        fields = '__all__'
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.PeriodoLectivo.objects.filter(nombre=nombre, eliminado=False)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El periodo lectivo ya existe.'})
        return attrs

class JornadaSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Jornada
        fields = '__all__'
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.Jornada.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La jornada ya existe.'})
        return attrs

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Curso
        fields = '__all__'
    def validate (self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.Curso.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El curso ya existe.'})
        return attrs

class GradoSerializer(serializers.ModelSerializer):
    docente = serializers.PrimaryKeyRelatedField(queryset=academico_models.Docente.objects.filter(activo=True), required=False)
    curso = serializers.PrimaryKeyRelatedField(queryset=academico_models.Curso.objects.filter(activo=True))
    periodo_lectivo = serializers.PrimaryKeyRelatedField(queryset=academico_models.PeriodoLectivo.objects.filter(eliminado=False))
    jornada = serializers.PrimaryKeyRelatedField(queryset=academico_models.Jornada.objects.filter(activo=True))
    estudiantes = serializers.PrimaryKeyRelatedField(queryset=academico_models.Estudiante.objects.filter(activo=True), many=True, required=False)
    class Meta:
        model = academico_models.Grado
        fields = '__all__'

class DetalleGradoSerializer(serializers.ModelSerializer):
    grado = serializers.PrimaryKeyRelatedField(
        queryset=academico_models.Grado.objects.filter(
            periodo_lectivo__eliminado=False,
            periodo_lectivo__en_curso=True,
            activo=True
        )
    )
    estudiante = serializers.PrimaryKeyRelatedField(
        queryset=academico_models.Estudiante.objects.filter(
            activo = True
        )
    )
    class Meta:
        model = academico_models.DetalleGrado
        fields = '__all__'
        
class RepresentanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Representante
        fields = '__all__'
    def validate(self, attrs):
        cedula = attrs.get('cedula')
        qs = academico_models.Representante.objects.filter(cedula=cedula, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El representante con este nro de cédula ya existe.'})
        return attrs

class EstudianteSerializer(serializers.ModelSerializer):
    representante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Representante.objects.filter(activo=True))
    class Meta:
        model = academico_models.Estudiante
        fields = '__all__'
    def validate(self, attrs):
        cedula = attrs.get('cedula')
        qs = academico_models.Estudiante.objects.filter(cedula=cedula, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El estudiante con este nro de cédula ya existe.'})
        return attrs

class AsignaturaSerializer(serializers.ModelSerializer):
    especialidad = serializers.PrimaryKeyRelatedField(queryset=academico_models.Especialidad.objects.filter(activo=True))
    class Meta:
        model = academico_models.Asignatura
        fields = '__all__'
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = academico_models.Asignatura.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La asignatura ya existe.'})
        return attrs
    
class PlanEstudioSerializer(serializers.ModelSerializer):
    curso = serializers.PrimaryKeyRelatedField(queryset= academico_models.Curso.objects.filter(activo=True))
    class Meta:
        model = academico_models.PlanEstudio
        fields = '__all__'
        
class DetallePlanEstudioSerializer(serializers.ModelSerializer):
    plan_estudio = serializers.PrimaryKeyRelatedField(queryset=academico_models.PlanEstudio.objects.all())
    asignatura = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.filter(activo=True))
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = '__all__'

