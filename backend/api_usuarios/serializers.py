from django.contrib.auth.models import (User, Group)
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from . models import CustomUser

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
