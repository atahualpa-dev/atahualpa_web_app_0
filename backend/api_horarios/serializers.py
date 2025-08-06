from rest_framework import serializers
from .models import ActividadComplementaria, BloqueHorario
import api_academico.serializers as academico_serializers
import api_academico.models as academico_models

class ActividadComplementariaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActividadComplementaria
        fields = '__all__'
    def validate(self, attrs):
        nombre = attrs.get('nombre')
        qs = ActividadComplementaria.objects.filter(nombre=nombre, activo=True)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError({'error': 'La actividad complementaria ya existe.'})
        return attrs
    

class BloqueHorarioSerializer(serializers.ModelSerializer):
    jornada_detalle = serializers.SerializerMethodField()
    jornada = serializers.PrimaryKeyRelatedField(queryset= academico_models.Jornada.objects.all(), write_only=True, required=False)
    class Meta:
        model = BloqueHorario
        fields = '__all__'
    def get_jornada_detalle(self, instance):
        if instance.jornada:
            return academico_serializers.JornadaSerializer(instance.jornada).data
        else:
            return None
