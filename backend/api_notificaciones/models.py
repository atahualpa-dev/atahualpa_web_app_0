from django.db import models
import api_usuarios.models as usuarios_models
import api_academico.models as academico_models

# Create your models here.
class Notificacion(models.Model):
    remitente = models.ForeignKey(usuarios_models.CustomUser, on_delete=models.CASCADE)
    destinatarios_internos = models.ManyToManyField(usuarios_models.CustomUser, related_name='destinatarios_internos', blank=True)
    periodo_lectivo = models.ForeignKey(academico_models.PeriodoLectivo, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=50, default="INTERNO") #INTERNO, EXTERNO
    fecha_envio = models.DateTimeField(auto_now_add=True)
    asunto = models.CharField(max_length=255)
    mensaje = models.TextField()
    archivo_url = models.CharField(max_length=255, blank=True, null=True)
    def __str__(self):
        return self.asunto
    class Meta:
        db_table = 'notificaciones'
        ordering = ['id']
        
class DestinatarioExterno(models.Model):
    notificacion = models.ForeignKey(Notificacion, on_delete=models.CASCADE, related_name='destinatarios_externos')
    correo = models.EmailField()
    def __str__(self):
        return self.correo
    class Meta:
        db_table = 'destinatarios_externos'
        ordering = ['id']