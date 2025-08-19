from rest_framework import serializers
import api_notificaciones.models as notificaciones_models
import api_usuarios.models as usuarios_models
import api_academico.models as academico_models
import api_usuarios.serializers as usuarios_serializers
import api_usuarios.simple_serializers as usuarios_simple_serializers

class NotificacionSerializer(serializers.ModelSerializer):
    destinatarios_externos = serializers.ListField(
        child=serializers.EmailField(),
        required=False,
        write_only=True
    )
    detalle_destinatarios_externos = serializers.SerializerMethodField()
    detalle_destinatarios_internos = serializers.SerializerMethodField()
    class Meta:
        model = notificaciones_models.Notificacion
        fields = '__all__'
    remitente = serializers.PrimaryKeyRelatedField(
        queryset=usuarios_models.CustomUser.objects.all(),
        write_only=True,
        required=False
    )
    periodo_lectivo = serializers.PrimaryKeyRelatedField(
        queryset=academico_models.PeriodoLectivo.objects.all(),
        write_only=True
    )
    destinatarios_internos = serializers.PrimaryKeyRelatedField(
        queryset=usuarios_models.CustomUser.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    def get_detalle_destinatarios_internos(self, obj):
        destinatarios = obj.destinatarios_internos.all()
        return usuarios_serializers.UserSerializer(destinatarios, many=True).data

    def get_detalle_destinatarios_externos(self, obj):
        destinatarios = obj.destinatarios_externos.all()
        return DestinatarioExternoSerializer(destinatarios, many=True).data
    remitente_detalle = serializers.SerializerMethodField()
    def get_remitente_detalle(self, obj):
        return usuarios_simple_serializers.CustomUserSimpleSerializer(obj.remitente).data
    archivo = serializers.FileField(write_only=True, required=False)

    def create(self, validated_data):
        destinatarios_externos = validated_data.pop("destinatarios_externos", [])
        validated_data.pop('archivo', None)
        notificacion = super().create(validated_data)
        for correo in destinatarios_externos:
            notificaciones_models.DestinatarioExterno.objects.create(
                notificacion=notificacion,
                correo=correo
            )
        return notificacion

class DestinatarioExternoSerializer(serializers.ModelSerializer):
    class Meta:
        model = notificaciones_models.DestinatarioExterno
        fields = ['id', 'correo']
    correo = serializers.EmailField(required=True)