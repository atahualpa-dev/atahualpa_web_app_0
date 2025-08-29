from django.contrib.auth.models import (User, Group)
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from . models import (CustomUser, SolicitudRecuperacionCuenta)
from . import simple_serializers

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        
        user = self.user
        if not user.is_active or user.borrado:
            raise serializers.ValidationError("User account is inactive.")

        docente = None
        if hasattr(user, 'docentes') and user.docentes.all().exists():
            docente = user.docentes.all().first()

        data.update({
            'user_id': self.user.id,
            'username': self.user.username,
            'groups': list(self.user.groups.values_list('name', flat=True)),
            'permissions': list(self.user.get_all_permissions()),
            'docente_id': docente.id if docente else None,
            'docente_primer_nombre': docente.primer_nombre if docente else None,
            'docente_apellido_paterno': docente.apellido_paterno if docente else None,
            'email': self.user.email if self.user.email else None
        })
        return data
    
class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id', 'name']
    
class UserSerializer(serializers.ModelSerializer):
    groups = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all(), many=True, required=False)
    password = serializers.CharField(write_only=True, required=False)

    docente_id = serializers.SerializerMethodField()
    docente_primer_nombre = serializers.SerializerMethodField()
    docente_apellido_paterno = serializers.SerializerMethodField()

    class Meta:
        model = CustomUser
        fields = [
            'id', 'username', 'first_name', 'last_name', 'groups', 'email', 'is_active', 'borrado', 'password',
            'docente_id', 'docente_primer_nombre', 'docente_apellido_paterno'
        ]

    def get_docente_id(self, obj):
        docente = getattr(obj, 'docentes', None)
        if docente and hasattr(docente, 'all') and docente.all().exists():
            # Si existen varios, tomamos el primero
            return docente.all().first().id
        return None

    def get_docente_primer_nombre(self, obj):
        docente = getattr(obj, 'docentes', None)
        if docente and hasattr(docente, 'all') and docente.all().exists():
            return docente.all().first().primer_nombre
        return None

    def get_docente_apellido_paterno(self, obj):
        docente = getattr(obj, 'docentes', None)
        if docente and hasattr(docente, 'all') and docente.all().exists():
            return docente.all().first().apellido_paterno
        return None

    def create(self, validated_data):
        groups_data = validated_data.pop('groups', [])
        password = validated_data.pop('password')
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()
        user.groups.set(groups_data)
        return user

    def update(self, instance, validated_data):
        groups_data = validated_data.pop('groups', None)
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        if groups_data is not None:
            instance.groups.set(groups_data)
        return instance

from django.utils import timezone
class UserProfileSerializer(serializers.ModelSerializer):
    cambio_contrasena_autorizado = serializers.SerializerMethodField()
    password = serializers.CharField(write_only=True, required=False, allow_blank=True) 
    class Meta:
        model = CustomUser
        fields = ['id', 
                    'username', 
                    'first_name', 
                    'last_name', 
                    'email', 
                    'password',
                    'fecha_contrasena_cambiada',
                    'cambio_contrasena_autorizado']
        
    def get_cambio_contrasena_autorizado(self, obj):
        if not obj.fecha_contrasena_cambiada:
            return True
        dias_transcurridos = (timezone.now() - obj.fecha_contrasena_cambiada).days
        return dias_transcurridos >= 30
    
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        current_password = instance.password
        if password and password != current_password:
            instance.set_password(password)
        instance.save()
        return instance

class SolicitudRecuperacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolicitudRecuperacionCuenta
        fields = ['id', 'fecha_solicitud', 'fecha_aprobacion', 'aprobado', 'activo', 'user_detalle', 'admin_detalle']
        read_only_fields = ['id', 'fecha_solicitud', 'fecha_aprobacion', 'aprobado', 'activo']
    admin_detalle = serializers.SerializerMethodField()
    user_detalle = serializers.SerializerMethodField()
    
    def get_admin_detalle(self, instance):
        if instance.admin:
            return simple_serializers.CustomUserSimpleSerializer(instance.admin).data
    def get_user_detalle(self, instance):
        if instance.user:
            return simple_serializers.CustomUserSimpleSerializer(instance.user).data
class SolicitudEmailSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    def validate_email(self, email):
        if SolicitudRecuperacionCuenta.objects.filter(user__email=email, activo=True, token__isnull=False, token_used=False).exists():
            raise serializers.ValidationError("Ya se ha enviado una solicitud de recuperación de contraseña para este correo.")
        return email
class AprobarSolicitudSerializer(serializers.Serializer):
    solicitud_id = serializers.IntegerField(required=True)
    aprobado = serializers.BooleanField(required=True)
class ReestablecerPasswordSerializer(serializers.Serializer):
    token = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
