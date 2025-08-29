from django.db import models
from django.contrib.auth.models import AbstractUser
import secrets
from django.utils import timezone
from datetime import timedelta

class CustomUser(AbstractUser):
    borrado = models.BooleanField(default=False)
    fecha_contrasena_cambiada = models.DateTimeField(null=True, blank=True)
    
class SolicitudRecuperacionCuenta(models.Model):
    admin = models.ForeignKey(CustomUser, on_delete=models.PROTECT, null=True, blank=True, related_name='admin')
    user = models.ForeignKey(CustomUser, on_delete=models.PROTECT, related_name='user')
    fecha_solicitud = models.DateTimeField(auto_now_add=True)
    fecha_aprobacion = models.DateTimeField(null=True, blank=True)
    aprobado = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    token = models.CharField(max_length=100, null=True, blank=True)
    expires_at = models.DateTimeField(null=True, blank=True)
    token_used = models.BooleanField(default=False)
    class Meta:
        db_table = 'solicitudes_recuperacion_cuenta'
        ordering = ['id']
        
    def generate_token(self):
        if self.aprobado and self.activo and not self.token:
            self.token = secrets.token_urlsafe(50)
            self.expires_at = timezone.now() + timedelta(days=2)
            self.save()
        return self.token

    def aprobar(self, admin):
        self.admin = admin
        self.aprobado = True
        self.fecha_aprobacion = timezone.now()
        self.generate_token()  
        self.save()
    def rechazar(self, admin):
        self.admin = admin
        self.aprobado = False
        self.fecha_aprobacion = timezone.now()
        self.save()
    def token_valido(self):
        return (
            self.aprobado and 
            self.activo and
            not self.token_used and
            self.token and
            self.expires_at and
            self.expires_at > timezone.now()
        )
    def marcar_token_usado(self):
        self.token_used = True
        self.save()