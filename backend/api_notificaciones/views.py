from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets, permissions
from rest_framework.decorators import action, permission_classes, api_view
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
import api_notificaciones.models as models
import api_notificaciones.serializers as serializers
from django.db.models import Q
import tempfile
from rest_framework.parsers import MultiPartParser, FormParser
from firebase_admin import storage
import os
from datetime import datetime
from django.http import FileResponse
from .tasks import enviar_notificacion_externa
class NotificacionViewSet(viewsets.ModelViewSet):
    queryset = models.Notificacion.objects.all()
    serializer_class = serializers.NotificacionSerializer
    parser_classes = [MultiPartParser, FormParser]
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        queryset = models.Notificacion.objects.filter(
            periodo_lectivo__en_curso=True,
            periodo_lectivo__eliminado=False
        )
        queryset = queryset.filter(
            Q(remitente=user) | Q(destinatarios_internos__in=[user])
        ).distinct().order_by('-fecha_envio')
        return queryset
    
    def perform_create(self, serializer):
        archivo = self.request.FILES.get('archivo')
        archivo_url = None
        if archivo and archivo.size > 10 * 1024 * 1024:  #10mb
            raise serializers.ValidationError("El archivo no puede exceder los 10MB.")
        if archivo:
            bucket = storage.bucket()
            blob = bucket.blob(f"notificaciones/{datetime.now().strftime('%Y%m%d%H%M%S')}_{archivo.name}")
            blob.upload_from_file(archivo.file, content_type=archivo.content_type)
            archivo_url = blob.name 

        notificacion = serializer.save(
            remitente=self.request.user,
            archivo_url=archivo_url
        )
        
        destinatarios_ids = self.request.data.get('destinatarios_internos', [])
        if destinatarios_ids:
            if isinstance(destinatarios_ids, str):
                destinatarios_ids = destinatarios_ids.split(',')
            notificacion.destinatarios_internos.set(destinatarios_ids)

        if notificacion.tipo.lower() == 'externo':
            if not models.DestinatarioExterno.objects.filter(notificacion=notificacion).exists():
                raise serializers.ValidationError("Debe agregar al menos un destinatario externo.")
            enviar_notificacion_externa.delay(notificacion.id)
            

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def obtener_archivo(request):
    archivo_url = request.data.get('archivo_url')
    if not archivo_url:
        return Response({'error': 'No se proporcionó archivo_url'}, status=status.HTTP_400_BAD_REQUEST)
    bucket = storage.bucket()
    blob = bucket.blob(archivo_url)
    if not blob.exists():
        return Response({'error': 'Archivo no encontrado'}, status=status.HTTP_404_NOT_FOUND)
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        blob.download_to_filename(temp_file.name)
        temp_file.close()
        filename = os.path.basename(archivo_url)
        with open(temp_file.name, 'rb') as f:
            response = FileResponse(f.read(), as_attachment=True, filename=filename)
    finally:
        os.unlink(temp_file.name)
    return response


from api_notificaciones.email_utils import get_global_emails_queryset
from api_notificaciones.pagination import GlobalEmailPagination
from django.db.models import Q

class GlobalEmailAPIView(APIView):
    pagination_class = GlobalEmailPagination
    permission_classes = [IsAuthenticated]
    def get(self, request):
        queryset = get_global_emails_queryset()
        search = request.query_params.get('search', None)
        if search:
            queryset = get_global_emails_queryset(search=search)
        paginator = self.pagination_class()
        page = paginator.paginate_queryset(queryset, request)
        emails = [item['correo_electronico'] for item in page] if page else []
        return paginator.get_paginated_response(emails)