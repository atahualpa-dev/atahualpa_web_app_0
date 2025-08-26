from django.db import models
from api_usuarios.models import CustomUser

class RelacionLaboral(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'relaciones_laborales'
        ordering = ['id']
    def __str__(self):
        return self.nombre
    
class Funcion (models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'funciones'
        ordering = ['id']
    def __str__(self):
        return self.nombre
    
class Especialidad (models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'especialidades'
        ordering = ['id']
    def __str__(self):
        return self.nombre

class Docente(models.Model):
    cedula = models.CharField(max_length=30, unique=True)
    usuario = models.ForeignKey(CustomUser, on_delete=models.PROTECT, related_name='docentes', null=True, blank=True)
    class Categoria(models.TextChoices): 
        A = 'A', 'A'
        B = 'B', 'B'
        C = 'C', 'C'
        D = 'D', 'D'
        E = 'E', 'E'
        F = 'F', 'F'
        G = 'G', 'G'    
        H = 'H', 'H'
        I = 'I', 'I'
        CONTRATO = 'CONTRATO', 'CONTRATO'
    categoria = models.CharField(max_length=20, choices=Categoria.choices, null=True, blank=True)
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    apellido_paterno = models.CharField(max_length=50)
    apellido_materno = models.CharField(max_length=50, blank=True, null=True)
    nivel_educacion = models.CharField(max_length=50)
    titulo = models.CharField(max_length=300)
    fecha_nacimiento = models.DateField()
    fecha_ingreso_magisterio = models.DateField()
    fecha_ingreso_ie = models.DateField()
    direccion = models.CharField(max_length=300)
    correo_electronico = models.EmailField(unique=True)
    telefono = models.CharField(max_length=25, blank=True, null=True)
    class Horario(models.TextChoices):
        AMBOS = 'AMBOS', 'AMBOS'
        MATUTINA = 'MATUTINA', 'MATUTINA'
        VESPERTINA = 'VESPERTINA', 'VESPERTINA'
    horario = models.CharField(max_length=20, choices=Horario.choices, null=True, blank=True)
    relacion_laboral = models.ForeignKey(RelacionLaboral, on_delete=models.PROTECT)
    activo = models.BooleanField(default = True)
    
    #Relaciones muchos a muchos
    funciones = models.ManyToManyField(Funcion, related_name='docentes')
    especialidades = models.ManyToManyField(Especialidad, related_name='docentes')
    asignaturas = models.ManyToManyField('Asignatura', related_name='docentes')
    periodos_complementarios = models.ManyToManyField('api_horarios.ActividadComplementaria', through='api_horarios.PeriodoComplementarioDocente', related_name='periodos_complementarios_docentes')
    class Meta:
        db_table = 'docentes'
        ordering = ['id']
    def __str__(self):
        nombres = f"{self.primer_nombre} {self.segundo_nombre or ''}".strip()
        apellidos = f"{self.apellido_paterno} {self.apellido_materno or ''}".strip()
        return f"{nombres} {apellidos} ({self.cedula})"

class PeriodoLectivo(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    inicio = models.DateField()
    finalizacion = models.DateField()
    eliminado = models.BooleanField(default=False)
    en_curso = models.BooleanField(default=False)
    
    class Meta: 
        db_table = 'periodos_lectivos'
        ordering = ['id']
    def __str__(self):
        return self.nombre

class Jornada (models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    categoria = models.CharField(max_length=30, null=True, blank=True) #MATUTINA o VESPERTINA
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'jornadas'
        ordering = ['id']
    def __str__(self):
        return f"{self.nombre} ({self.hora_inicio}-{self.hora_fin})"

class Curso(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    class Subnivel(models.TextChoices):
        EGB = 'EGB', 'EGB'
        BGU = 'BGU', 'BGU'
        BT = 'BT', 'BT'
    subnivel = models.CharField(max_length=10, choices=Subnivel.choices, null=True, blank=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'cursos'
        ordering = ['id']
    def __str__(self):
        return self.nombre


class Grado(models.Model):
    docente = models.ForeignKey(Docente, on_delete=models.PROTECT) #tutor
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT)
    periodo_lectivo = models.ForeignKey(PeriodoLectivo, on_delete=models.PROTECT)
    jornada = models.ForeignKey(Jornada, on_delete=models.PROTECT)
    paralelo = models.CharField(max_length=5)
    nro_estudiantes = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    
    #Relaciones muchos a muchos
    estudiantes = models.ManyToManyField('Estudiante', through='DetalleGrado', related_name='grados')
    class Meta:
        db_table = 'grados'
        ordering = ['id']
    def __str__(self):
        return f"{self.paralelo} ({self.periodo_lectivo.nombre})"

class DetalleGrado(models.Model):
    grado = models.ForeignKey('Grado', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('Estudiante', on_delete=models.PROTECT)
    aprobado = models.BooleanField(default=False)
    class Meta:
        db_table = 'detalle_grados'
        unique_together = ('grado', 'estudiante')
    def __str__(self):
        return f"{self.estudiante} ({self.grado})"
        
class Representante(models.Model):
    cedula = models.CharField(max_length=30, unique=True)
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    apellido_paterno = models.CharField(max_length=50)
    apellido_materno = models.CharField(max_length=50, blank=True, null=True)
    direccion = models.CharField(max_length=150)
    correo_electronico = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'representantes'
        ordering = ['id']
    def __str__(self):
        nombres = f"{self.primer_nombre} {self.segundo_nombre or ''}".strip()
        apellidos = f"{self.apellido_paterno} {self.apellido_materno or ''}".strip()
        return f"{nombres} {apellidos} ({self.cedula})"
    
class Estudiante(models.Model):
    cedula = models.CharField(max_length=30, unique=True)
    representante = models.ForeignKey(Representante, on_delete=models.PROTECT)
    primer_nombre = models.CharField(max_length=50)
    segundo_nombre = models.CharField(max_length=50, blank=True, null=True)
    apellido_paterno = models.CharField(max_length=50)
    apellido_materno = models.CharField(max_length=50, blank=True, null=True)
    correo_electronico = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_nacimiento = models.DateField()
    activo = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'estudiantes'
        ordering = ['id']
    def __str__(self):
        nombres = f"{self.primer_nombre} {self.segundo_nombre or ''}".strip()
        apellidos = f"{self.apellido_paterno} {self.apellido_materno or ''}".strip()
        return f"{nombres} {apellidos} ({self.cedula})"
    
class Asignatura(models.Model):
    nombre = models.CharField(max_length=60, unique=True)
    es_optativa = models.BooleanField(default=False)
    es_tecnica = models.BooleanField(default=False)
    #especialidad = models.ForeignKey(Especialidad, on_delete=models.PROTECT, null=True, blank=True)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'asignaturas'
        ordering = ['id']
    def __str__(self):
        return self.nombre

class PlanEstudio(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.PROTECT, related_name='planes_estudio')
    periodos_pedagogicos_requeridos = models.IntegerField(default=0)
    #periodos_acompanamiento = models.IntegerField(default=1)
    #periodos_asignaturas_optativas = models.IntegerField(default=0)
    #periodos_bachillerato_tecnico = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)
    #Relacion muchos a muchos
    asignaturas = models.ManyToManyField('Asignatura', through='DetallePlanEstudio', related_name='planes_estudio')
    class Meta:
        db_table = 'planes_estudio'
        ordering = ['id']
    def __str__(self):
        return f"{self.curso}"

class DetallePlanEstudio(models.Model):
    plan_estudio = models.ForeignKey('PlanEstudio', on_delete=models.PROTECT)
    asignatura = models.ForeignKey('Asignatura', on_delete=models.PROTECT)
    nro_periodos = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'detalle_planes_estudio'
        unique_together = ('plan_estudio', 'asignatura')
    def __str__(self):
        return f"{self.asignatura.nombre} ({self.plan_estudio})"

# ------------------ MODELO DE ASISTENCIA ------------------
from api_horarios.models import BloqueHorario

class Asistencia(models.Model):
    ESTADO_CHOICES = [
        ("presente", "Presente"),
        ("ausente", "Ausente"),
        ("atraso", "Atraso"),
    ]
    docente = models.ForeignKey(Docente, on_delete=models.PROTECT)
    estudiante = models.ForeignKey(Estudiante, on_delete=models.PROTECT)
    asignatura = models.ForeignKey(Asignatura, on_delete=models.PROTECT)
    bloque_horario = models.ForeignKey(BloqueHorario, on_delete=models.PROTECT)
    fecha = models.DateField()
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES)
    justificacion = models.TextField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'asistencias'
        unique_together = ('docente', 'estudiante', 'asignatura', 'bloque_horario', 'fecha')
        ordering = ['-fecha', 'bloque_horario']

    def __str__(self):
        return f"{self.fecha} - {self.estudiante} - {self.estado}"
