from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from .models import Notificacion, DestinatarioExterno
import os
from firebase_admin import storage, credentials
import firebase_admin
import api.settings as settings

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
        temp_file = '/tmp/' + os.path.basename(notificacion.archivo_url)
        blob.download_to_filename(temp_file)
        try:
            email.attach_file(temp_file)
        finally:
            if os.path.exists(temp_file):
                os.remove(temp_file)
    email.send()