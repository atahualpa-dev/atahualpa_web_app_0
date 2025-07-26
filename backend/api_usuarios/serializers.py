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
        
        data.update({
            'user_id': self.user.id,
            'username': self.user.username,
            'groups': list(self.user.groups.values_list('name', flat=True)),
            'permissions': list(self.user.get_all_permissions())
        })
        return data
    
class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id', 'name']
    
class UserSerializer(serializers.ModelSerializer):
    groups = serializers.PrimaryKeyRelatedField(queryset=Group.objects.all(), many=True, required=False)
    password = serializers.CharField(write_only=True, required=False)  # Cambia a required=False

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'first_name', 'last_name', 'groups', 'email', 'is_active', 'borrado', 'password']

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
