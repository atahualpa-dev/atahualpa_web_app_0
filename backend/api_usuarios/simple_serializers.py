from . import models
from rest_framework import serializers

class CustomUserSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.CustomUser
        fields = ('id', 'username', 'email', 'first_name', 'last_name')