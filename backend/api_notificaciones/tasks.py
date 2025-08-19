from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from .models import Notificacion, DestinatarioExterno
import os
from firebase_admin import storage, credentials
import firebase_admin
import api.settings as settings
import tempfile
import mimetypes

@shared_task
def enviar_notificacion_externa(notificacion_id):
    notificacion = Notificacion.objects.get(id=notificacion_id)
    if not firebase_admin._apps:
        cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS)
        firebase_admin.initialize_app(cred, {
            'storageBucket': settings.FIREBASE_STORAGE_BUCKET
        })
    subject = notificacion.asunto
    from_email = settings.DEFAULT_FROM_EMAIL
    destinatarios = []
    if notificacion.destinatarios_externos.exists():
        destinatarios = [externo.correo for externo in DestinatarioExterno.objects.filter(notificacion=notificacion)]
    else:
        destinatarios = [user.email for user in notificacion.destinatarios_internos.all()]
    to_emails = destinatarios
    email = EmailMultiAlternatives(
        subject=subject,
        body=notificacion.mensaje,
        from_email=from_email,
        to=to_emails
    )
    if notificacion.archivo_url:
        bucket = storage.bucket()
        blob = bucket.blob(notificacion.archivo_url)
        filename = os.path.basename(notificacion.archivo_url)
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(filename)[1])
        try:
            blob.download_to_filename(temp_file.name)
            temp_file.close()
            with open(temp_file.name, "rb") as f:
                email.attach(filename, f.read(), blob.content_type)
        finally:
            if os.path.exists(temp_file.name):
                os.remove(temp_file.name)
    email.send()