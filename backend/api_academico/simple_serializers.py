from rest_framework import serializers
from . import models as academico_models

class RelacionLaboralSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.RelacionLaboral
        fields = ['id', 'nombre']

class FuncionSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Funcion
        fields = ['id', 'nombre']
    
class EspecialidadSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = academico_models.Especialidad
        fields = ['id', 'nombre']