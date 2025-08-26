from rest_framework import serializers
from . import models as academico_models
from api_usuarios.models import CustomUser
from . import simple_serializers
import api_usuarios.simple_serializers as usuarios_serializers
import api_horarios.models as horarios_models
import api_horarios.serializers as horarios_serializers
import api_horarios.simple_serializers as horarios_simple_serializers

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
    class Meta:
        model = academico_models.Docente
        fields = '__all__'
    #POST, PUT Y PATCH
    usuario = serializers.PrimaryKeyRelatedField(queryset=CustomUser.objects.all(), write_only=True)
    relacion_laboral = serializers.PrimaryKeyRelatedField(queryset=academico_models.RelacionLaboral.objects.all(), write_only=True
    )
    funciones = serializers.PrimaryKeyRelatedField(queryset=academico_models.Funcion.objects.all()
        , many=True, required=False, write_only=True
    )
    especialidades = serializers.PrimaryKeyRelatedField(queryset=academico_models.Especialidad.objects.all()
        , many=True, required=False, write_only=True
    )
    asignaturas = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.all(), 
        many=True, required=False, write_only=True)
    #CAMPOS DE LECTURA
    relacion_laboral_detalle = serializers.SerializerMethodField()
    funciones_detalle = serializers.SerializerMethodField()
    especialidades_detalle = serializers.SerializerMethodField()
    asignaturas_detalle = serializers.SerializerMethodField()
    usuario_detalle = serializers.SerializerMethodField()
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
        asignaturas = validated_data.pop('asignaturas', [])
        docente = super().create(validated_data)
        docente.funciones.set(funciones)
        docente.especialidades.set(especialidades)
        docente.asignaturas.set(asignaturas)
        return docente
    def update(self, instance, validated_data):
        funciones = validated_data.pop('funciones', None)
        especialidades = validated_data.pop('especialidades', None)
        asignaturas = validated_data.pop('asignaturas', None)
        instance = super().update(instance, validated_data)
        if funciones is not None:
            instance.funciones.set(funciones)
        if especialidades is not None:
            instance.especialidades.set(especialidades)
        if asignaturas is not None:
            instance.asignaturas.set(asignaturas)
        return instance
    
    def get_relacion_laboral_detalle(self, instance):
        if instance.relacion_laboral:
            return simple_serializers.RelacionLaboralSimpleSerializer(instance.relacion_laboral).data
        else:
            return None
    def get_funciones_detalle(self, instance):
        funciones_activas = instance.funciones.filter(activo=True)
        return simple_serializers.FuncionSimpleSerializer(funciones_activas, many=True).data
    def get_especialidades_detalle(self, instance):
        especialidades_activas = instance.especialidades.filter(activo=True)
        return simple_serializers.EspecialidadSimpleSerializer(especialidades_activas, many=True).data
    def get_asignaturas_detalle(self, instance):
        asignaturas_activas = instance.asignaturas.filter(activo=True)
        return simple_serializers.AsignaturaSimpleSerializer(asignaturas_activas, many=True).data
    def get_usuario_detalle(self, instance):
        return usuarios_serializers.CustomUserSimpleSerializer(instance.usuario).data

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
    bloques_horarios_detalle = serializers.SerializerMethodField()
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
    def get_bloques_horarios_detalle(self, instance):
        if horarios_models.BloqueHorario.objects.filter(jornada=instance, activo=True).exists():
            horarios= horarios_models.BloqueHorario.objects.filter(jornada=instance, activo=True, dia='LUNES')
            return horarios_simple_serializers.BloqueHorarioSimpleSerializer(horarios, many=True).data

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
    class Meta:
        model = academico_models.Grado
        fields = '__all__'
    #POST, PUT, PATCH
    docente = serializers.PrimaryKeyRelatedField(queryset=academico_models.Docente.objects.all(), required=False, write_only=True)
    curso = serializers.PrimaryKeyRelatedField(queryset=academico_models.Curso.objects.all(), write_only=True)
    periodo_lectivo = serializers.PrimaryKeyRelatedField(queryset=academico_models.PeriodoLectivo.objects.all(), write_only=True)
    jornada = serializers.PrimaryKeyRelatedField(queryset=academico_models.Jornada.objects.all(), write_only=True)
    #CAMPOS DE LECTURA
    docente_detalle = serializers.SerializerMethodField()
    curso_detalle = serializers.SerializerMethodField()
    periodo_lectivo_detalle = serializers.SerializerMethodField()
    jornada_detalle = serializers.SerializerMethodField()
    estudiantes_detalle = serializers.SerializerMethodField()
    def get_docente_detalle(self, instance):
        if instance.docente:
            return simple_serializers.DocenteSimpleSerializer(instance.docente).data
        else:
            return None
    def get_curso_detalle(self, instance):
        if instance.curso:
            return simple_serializers.CursoSimpleSerializer(instance.curso).data
        else:
            return None
    def get_periodo_lectivo_detalle(self, instance):
        if instance.periodo_lectivo:
            return simple_serializers.PeriodoLectivoSimpleSerializer(instance.periodo_lectivo).data
        else:
            return None
    def get_jornada_detalle(self, instance):
        if instance.jornada:
            return simple_serializers.JornadaSimpleSerializer(instance.jornada).data
        else:
            return None
    def get_estudiantes_detalle(self, instance):
        detalles = academico_models.DetalleGrado.objects.filter(grado=instance, estudiante__activo=True)
        return [{
            'estudiante': simple_serializers.EstudianteSimpleSerializer(detalle.estudiante).data,
            'aprobado': detalle.aprobado
        } for detalle in detalles]

class DetalleGradoSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetalleGrado
        fields = '__all__'
    #POST, PUT Y PATCH
    grado = serializers.PrimaryKeyRelatedField(queryset=academico_models.Grado.objects.all(), write_only=True)
    estudiante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Estudiante.objects.all(), write_only=True)
    #CAMPOS DE LECTURA
    grado_detalle = serializers.SerializerMethodField()
    estudiante_detalle = serializers.SerializerMethodField()
    def get_grado_detalle(self, instance):
        if instance.grado:
            return simple_serializers.GradoSimpleSerializer(instance.grado).data
        else:
            return None
    def get_estudiante_detalle(self, instance):
        if instance.estudiante:
            return simple_serializers.EstudianteSimpleSerializer(instance.estudiante).data
        else:
            return None
        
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
    class Meta:
        model = academico_models.Estudiante
        fields = '__all__'
    #POST, PUT, PATCH
    representante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Representante.objects.all(), write_only=True)
    #CAMPOS DE LECTURA
    representante_detalle = serializers.SerializerMethodField()
    def validate(self, attrs):
        cedula = attrs.get('cedula')
        qs = academico_models.Estudiante.objects.filter(cedula=cedula, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'El estudiante con este nro de cédula ya existe.'})
        return attrs
    def get_representante_detalle(self, instance):
        if instance.representante:
            return simple_serializers.RepresentanteSimpleSerializer(instance.representante).data
        else:
            return None
    
class AsignaturaSerializer(serializers.ModelSerializer):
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
    class Meta:
        model = academico_models.PlanEstudio
        fields = '__all__'
    #POST, PUT Y PATCH
    curso = serializers.PrimaryKeyRelatedField(queryset= academico_models.Curso.objects.all(), write_only=True)
    #CAMPOS DE LECTURA
    curso_detalle = serializers.SerializerMethodField()
    plan_estudio_detalle = serializers.SerializerMethodField()
    def validate(self, attrs):
        curso = attrs.get('curso')
        if curso:
            qs = academico_models.PlanEstudio.objects.filter(curso=curso, activo=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError({'error': 'Ya existe un Plan de Estudio para este curso.'})
        return attrs
    def get_curso_detalle(self, instance):
        if instance.curso:
            return simple_serializers.CursoSimpleSerializer(instance.curso).data
        else:
            return None
    def get_plan_estudio_detalle(self, instance):
        detalles = academico_models.DetallePlanEstudio.objects.filter(plan_estudio=instance)
        return simple_serializers.DetallePlanEstudioSimpleSerializer(detalles, many=True).data
    
class DetallePlanEstudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.DetallePlanEstudio
        fields = '__all__'
    #POST, PUT Y PATCH
    plan_estudio = serializers.PrimaryKeyRelatedField(queryset=academico_models.PlanEstudio.objects.all(), write_only=True)
    asignatura = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.all(), write_only=True)
    #CAMPOS DE LECTURA
    plan_estudio_detalle = serializers.SerializerMethodField()
    asignatura_detalle = serializers.SerializerMethodField()
    def get_plan_estudio_detalle(self, instance):
        if instance.plan_estudio:
            return simple_serializers.PlanEstudioSimpleSerializer(instance.plan_estudio).data
        else:
            return None
    def get_asignatura_detalle(self, instance):
        if instance.asignatura:
            return simple_serializers.AsignaturaSimpleSerializer(instance.asignatura).data
        else:
            return None

# ------------------ SERIALIZER DE ASISTENCIA ------------------
from api_horarios.models import BloqueHorario

class AsistenciaFaltaAtrasoSerializer(serializers.ModelSerializer):
    estudiante_nombre = serializers.SerializerMethodField()
    asignatura_nombre = serializers.SerializerMethodField()
    grado_nombre = serializers.SerializerMethodField()

    class Meta:
        model = academico_models.Asistencia
        fields = [
            'id', 'estudiante', 'estudiante_nombre', 'asignatura', 'asignatura_nombre',
            'bloque_horario', 'fecha', 'estado', 'justificacion', 'observaciones', 'grado_nombre'
        ]

    def get_estudiante_nombre(self, obj):
        est = obj.estudiante
        if not est:
            return ''
        nombre = getattr(est, 'primer_nombre', '') or getattr(est, 'first_name', '')
        apellido = getattr(est, 'apellido_paterno', '') or getattr(est, 'last_name', '')
        return f"{nombre} {apellido}".strip()

    def get_asignatura_nombre(self, obj):
        return obj.asignatura.nombre if obj.asignatura else ''

    def get_grado_nombre(self, obj):
        # Buscar el grado/paralelo del estudiante en el periodo lectivo actual
        detalle = academico_models.DetalleGrado.objects.filter(estudiante=obj.estudiante, grado__activo=True, grado__periodo_lectivo__en_curso=True).select_related('grado').first()
        if detalle and detalle.grado:
            grado = detalle.grado
            return f"{grado.curso.nombre} {grado.paralelo}" if grado.curso else grado.paralelo
        return ''

class AsistenciaSerializer(serializers.ModelSerializer):
    docente = serializers.PrimaryKeyRelatedField(queryset=academico_models.Docente.objects.all())
    estudiante = serializers.PrimaryKeyRelatedField(queryset=academico_models.Estudiante.objects.all())
    asignatura = serializers.PrimaryKeyRelatedField(queryset=academico_models.Asignatura.objects.all())
    bloque_horario = serializers.PrimaryKeyRelatedField(queryset=BloqueHorario.objects.all())

    class Meta:
        model = academico_models.Asistencia
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')

