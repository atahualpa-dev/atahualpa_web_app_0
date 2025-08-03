from . import models
from rest_framework import serializers

class CustomUserSimpleSerializer(serializers.ModelSerializer):
    username = serializers.SerializerMethodField()
    email = serializers.SerializerMethodField()
    class Meta:
        model = models.CustomUser
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'is_active', 'borrado')
    def get_username(self, obj):
        username = obj.username.split('_')[1]
        return username
    def get_email(self, obj):
        email = obj.email.split('_')[1]
        return email