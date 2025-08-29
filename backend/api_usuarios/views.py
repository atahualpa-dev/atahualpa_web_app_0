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
from .serializers import CustomTokenObtainPairSerializer, UserProfileSerializer
from rest_framework import viewsets
from . models import CustomUser
from rest_framework import filters, generics
from . import models
from django.core.mail import send_mail
from rest_framework.permissions import BasePermission
import api.settings as settings


class IsInGroup(BasePermission):
    def has_permission(self, request, view):
        required_groups = getattr(view, 'required_groups', [])
        return request.user and request.user.is_authenticated and request.user.groups.filter(name__in=required_groups).exists()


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
        if self.action in ['exists_username', 'exists_email' ]:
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
        exclude_inactive = request.data.get('exclude_inactive')
        if not email:
            return Response({'error': 'El email es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = CustomUser.objects.filter(email=email, borrado=False)
        if user_id:
            qs = qs.exclude(id=user_id)
        if exclude_inactive == True:
            qs = qs.filter(is_active=True)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class ProfileUserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = serializers.UserProfileSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['GET'])
    def me(self, request):
        user = request.user
        serializer = UserProfileSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)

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
    
class SolicitudRecuperacionView(generics.ListCreateAPIView):
    queryset = models.SolicitudRecuperacionCuenta.objects.all().order_by('id')
    permission_classes = [IsAuthenticated]
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return serializers.SolicitudEmailSerializer
        return serializers.SolicitudRecuperacionSerializer
    
    def get_permissions(self):
        if self.request.method == 'POST':
            return [AllowAny()]
        return super().get_permissions()
    
    def get_queryset(self):
        if not self.request.user.groups.filter(name='super usuario').exists():
            return models.SolicitudRecuperacionCuenta.objects.none()
        return models.SolicitudRecuperacionCuenta.objects.filter(activo=True)
    def perform_create(self, serializer):
        email = serializer.validated_data['email']
        try:
            user = CustomUser.objects.get(email=email, borrado=False, is_active=True)
        except CustomUser.DoesNotExist:
            raise serializers.ValidationError({'error': 'El usuario no existe.'})
        models.SolicitudRecuperacionCuenta.objects.create(user=user)

class AprobarSolicitudRecuperacionView(generics.GenericAPIView):
    serializer_class = serializers.AprobarSolicitudSerializer
    permission_classes = [IsAuthenticated]
    def post(self, request):
        if not request.user.groups.filter(name='super usuario').exists():
            return Response({'error': "No cuentas con los permisos"}, status=status.HTTP_403_FORBIDDEN)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        solicitud = models.SolicitudRecuperacionCuenta.objects.get(
            id=serializer.validated_data['solicitud_id'],
            activo=True
        )
        if not solicitud:
            return Response({'error': 'Solicitud no encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        if serializer.validated_data['aprobado']:
            solicitud.aprobar(request.user)
            solicitud.generate_token()
            solicitud.save()
            self._enviar_email_recuperacion(solicitud)
            return Response({'success': True}, status=status.HTTP_200_OK)
        elif serializer.validated_data['aprobado'] == False:
            solicitud.rechazar(request.user)
            solicitud.save()
            return Response({'success': False}, status=status.HTTP_200_OK)
    def _enviar_email_recuperacion(self, solicitud):
        asunto = "Recuperación de cuenta de usuario - Atahualpa System"
        mensaje = f"""
        Hola {solicitud.user.username},\n
        Se ha aprobado su solicitud de recuperación de contraseña.
        Haga clic en el siguiente enlace y configure una nueva contraseña:\n
        {settings.FRONTEND_RESTORE_PASSWORD_VIEW}?token={solicitud.token}\n
        \n
        El enlace expirará en 24 horas.\n
        """
        destinatario = solicitud.user.email
        try:
            send_mail(
                subject=asunto,
                message=mensaje,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[destinatario],
                fail_silently=False
            )
        except Exception as e:
            print(f"Error al enviar el correo: {str(e)}")
        
class RestablecerPasswordView(generics.GenericAPIView):
    serializer_class = serializers.ReestablecerPasswordSerializer
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        token = serializer.validated_data['token']
        new_password = serializer.validated_data['new_password']
        try:
            solicitud = models.SolicitudRecuperacionCuenta.objects.filter(token=token, activo=True, token_used=False).first()
            if not solicitud or not solicitud.token_valido():
                return Response({'error': 'Token inválido o ya utilizado.'}, status=status.HTTP_400_BAD_REQUEST)
            user = solicitud.user
            user.set_password(new_password)
            user.save()
            solicitud.marcar_token_usado()
        except models.SolicitudRecuperacionCuenta.DoesNotExist:
            return Response({'error': 'Token inválido'},status=status.HTTP_400_BAD_REQUEST)
        return Response({'success': 'Contraseña restablecida.'}, status=status.HTTP_200_OK)

class DeleteSolicitudRecuperacionView(generics.DestroyAPIView):
    queryset = models.SolicitudRecuperacionCuenta.objects.all().order_by('id')
    serializer_class = serializers.SolicitudRecuperacionSerializer
    permission_classes = [IsAuthenticated]
    def destroy(self, request, *args, **kwargs):
        if not request.user.groups.filter(name='super usuario').exists():
            return Response({'error': "No cuentas con los permisos"}, status=status.HTTP_403_FORBIDDEN)
        instance = self.get_object()
        instance.activo = False
        instance.aprobado = False
        instance.token = None
        instance.token_used = False
        instance.admin = request.user
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def count_solicitudes_recuperacion(request):
    if not request.user.groups.filter(name='super usuario').exists():
        return Response({'error': "No cuentas con los permisos"}, status=status.HTTP_403_FORBIDDEN)
    count = models.SolicitudRecuperacionCuenta.objects.filter(activo=True, admin=None).count()
    return Response({'count': count}, status=status.HTTP_200_OK)