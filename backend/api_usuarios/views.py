from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import serializers
from django.contrib.auth.models import (User,Group)
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.permissions import (IsAuthenticated, AllowAny)
from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer
from rest_framework import viewsets
from . models import CustomUser
from rest_framework import filters

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    
class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = serializers.UserSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'first_name', 'last_name', 'email']
    
    def get_queryset(self):
        return CustomUser.objects.filter(borrado=False)
    def get_permissions(self):
        if self.action in ['exists_username', ]:
            return [AllowAny()]  
        return super().get_permissions()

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
        user = self.get_object()
        user.username = f'{user.id}_{user.username}_deleted'
        user.email = f'{user.id}_{user.email}_deleted'
        user.borrado = True
        user.is_active = False
        user.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=['POST'])
    def exists_username(self, request):
        username = request.data.get('username')
        user_id = request.data.get('user_id')
        exclude_inactive = request.data.get('exclude_inactive')
        if not username:
            return Response({'error': 'El nombre de usuario es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = CustomUser.objects.filter(username=username, borrado=False)
        if user_id:
            qs = qs.exclude(id=user_id)
        if exclude_inactive == True:
            qs = qs.filter(is_active=True)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['POST'])
    def exists_email(self, request):
        email = request.data.get('email')
        user_id = request.data.get('user_id')
        if not email:
            return Response({'error': 'El email es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = CustomUser.objects.filter(email=email, borrado=False)
        if user_id:
            qs = qs.exclude(id=user_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def groups(request):
    grupos = Group.objects.all()
    serializer = serializers.GroupSerializer(instance=grupos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        try:
            refresh_token = request.data['refresh']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Logout exitoso"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
class ConfirmPasswordView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        password = request.data.get('password')
        if not password:
            return Response({'error': 'La contraseña es requerida.', 'success': False}, status=status.HTTP_400_BAD_REQUEST)
        user = request.user
        if user.check_password(password):
            return Response({'success': True}, status=status.HTTP_200_OK)
        return Response({'error': 'La contraseña es incorrecta.', 'success': False}, status=status.HTTP_400_BAD_REQUEST)