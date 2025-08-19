from rest_framework import serializers
import api_notificaciones.models as models
import api_usuarios.models as usuarios_models
import api_academico.models as academico_models
import api_usuarios.serializers as usuarios_serializers
import api_usuarios.simple_serializers as usuarios_simple_serializers

class NotificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Notificacion
        fields = '__all__'
    remitente = serializers.PrimaryKeyRelatedField(queryset=usuarios_models.CustomUser.objects.all(), write_only=True, required=False)
    periodo_lectivo = serializers.PrimaryKeyRelatedField(queryset=academico_models.PeriodoLectivo.objects.all(), write_only=True)
    destinatarios = serializers.PrimaryKeyRelatedField(
        queryset=usuarios_models.CustomUser.objects.all(),
        many=True,
        write_only=True,
        required=False
    )
    detalle_destinatarios = serializers.SerializerMethodField()
    def get_detalle_destinatarios(self, obj):
        if self.destinatarios:
            destinatarios = obj.destinatarios.all()
            return usuarios_serializers.UserSerializer(destinatarios, many=True).data
        return None
    remitente_detalle = serializers.SerializerMethodField()
    def get_remitente_detalle(self, obj):
        return usuarios_simple_serializers.CustomUserSimpleSerializer(obj.remitente).data
    
    archivo = serializers.FileField(write_only=True, required=False)
    def create(self, validated_data):
        validated_data.pop('archivo', None)
        return super().create(validated_data)