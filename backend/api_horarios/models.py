from django.db import models

# Create your models here.
class ActividadComplementaria(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'actividades_complementarias'
        ordering = ['id']
    def __str__(self):
        return self.nombre
    
class PeriodoComplementarioDocente(models.Model):
    actividad_complementaria = models.ForeignKey(ActividadComplementaria, on_delete=models.PROTECT)
    docente = models.ForeignKey('api_academico.Docente', on_delete=models.PROTECT)
    periodo_lectivo = models.ForeignKey('api_academico.PeriodoLectivo', on_delete=models.PROTECT)
    nro_periodos = models.IntegerField(default=0)
    class Meta:
        db_table = 'periodos_complementarios_docentes'
        ordering = ['id']
    def __str__(self):
        return self.actividad_complementaria

class PeriodoPedagogicoDocente(models.Model):
    docente = models.ForeignKey('api_academico.Docente', on_delete=models.PROTECT)
    asignatura = models.ForeignKey('api_academico.Asignatura', on_delete=models.PROTECT)
    grado = models.ForeignKey('api_academico.Grado', on_delete=models.PROTECT)
    especialidad = models.ForeignKey('api_academico.Especialidad', on_delete=models.PROTECT, null=True, blank=True)
    periodo_lectivo = models.ForeignKey('api_academico.PeriodoLectivo', on_delete=models.PROTECT)
    nro_periodos = models.IntegerField(default=0)
    class Meta:
        db_table = 'periodos_pedagogicos_docentes'
        ordering = ['id']
        
class BloqueHorario(models.Model):
    class Dia(models.TextChoices):
        LUNES = 'LUNES', 'LUNES'
        MARTES = 'MARTES', 'MARTES'
        MIERCOLES = 'MIÉRCOLES', 'MIÉRCOLES'
        JUEVES = 'JUEVES', 'JUEVES'
        VIERNES = 'VIERNES', 'VIERNES'
    dia = models.CharField(max_length=20, choices=Dia.choices)
    jornada = models.ForeignKey('api_academico.Jornada', on_delete=models.PROTECT)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'bloques_horarios'
        ordering = ['id']
        
class Horario(models.Model):
    asignatura = models.ForeignKey('api_academico.Asignatura', on_delete=models.PROTECT)
    bloque_horario = models.ForeignKey(BloqueHorario, on_delete=models.PROTECT)
    docente = models.ForeignKey('api_academico.Docente', on_delete=models.PROTECT, related_name='horarios_docente')
    grado = models.ForeignKey('api_academico.Grado', on_delete=models.PROTECT)
    periodo_lectivo = models.ForeignKey('api_academico.PeriodoLectivo', on_delete=models.PROTECT)
    class Meta:
        db_table = 'horarios'
        ordering = ['id']


