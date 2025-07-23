from rest_framework import serializers
from .models import ActividadComplementaria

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
