from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import serializers
from django.contrib.auth.models import (User,Group)
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import action

from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer
from rest_framework import viewsets
from . models import CustomUser
from rest_framework import filters

""""@api_view(['POST'])
def login(request):
    user = get_object_or_404(User, username=request.data['username'])
    if not user.check_password(request.data['password']):
        return Response({'error':'Credenciales incorrectas'}, status=status.HTTP_400_BAD_REQUEST)
    token, created = Token.objects.get_or_create(user=user)
    serializer = serializers.UserSerializer(instance=user)
    return Response({'token':token.key, 
                        'user':serializer.data}, 
                        status=status.HTTP_200_OK)"""
                        
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    
class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all().order_by('username')
    serializer_class = serializers.UserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'first_name', 'last_name', 'email']

    def update(self, request, *args, **kwargs):
        if int(kwargs['pk']) == request.user.id:
            return Response({'detail': 'No puedes editar tus propios roles o privilegios.'}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        if int(kwargs['pk']) == request.user.id:
            return Response({'detail': 'No puedes editar tus propios roles o privilegios.'}, status=status.HTTP_403_FORBIDDEN)
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if int(kwargs['pk']) == request.user.id:
            return Response({'detail': 'No puedes eliminar tu propio usuario.'}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)

    @action(detail=False, methods=['POST'])
    def existe(self, request):
        username = request.data.get('username')
        if not username:
            return Response({'error': 'El nombre de usuario es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        exists = CustomUser.objects.filter(username=username).exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def groups(request):
    grupos = Group.objects.all()
    serializer = serializers.GroupSerializer(instance=grupos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)