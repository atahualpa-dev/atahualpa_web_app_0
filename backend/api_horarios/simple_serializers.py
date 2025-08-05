import api_academico
from . import models
from rest_framework import serializers

class BloqueHorarioSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.BloqueHorario
        fields = '__all__'