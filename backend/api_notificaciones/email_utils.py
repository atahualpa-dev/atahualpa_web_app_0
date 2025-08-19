from django.db import models
from django.db.models import Q
import api_usuarios.models as usuarios_models
import api_academico.models as academico_models

def get_global_emails_queryset(search=None, extra_filters=None):
    """
    Devuelve un queryset con todos los emails activos del sistema
    con opción de búsqueda y filtros
    """
    qs_usuarios = usuarios_models.CustomUser.objects.filter(
        is_active=True, 
        borrado=False, 
        email__isnull=False
    ).exclude(email__exact='')
    if search:
        qs_usuarios = qs_usuarios.filter(email__icontains=search)
    qs_usuarios = qs_usuarios.annotate(
        correo_electronico=models.F('email')
    ).values('correo_electronico')
    
    qs_docentes = academico_models.Docente.objects.filter(
        activo=True, 
        correo_electronico__isnull=False
    ).exclude(correo_electronico__exact='')
    if search:
        qs_docentes = qs_docentes.filter(correo_electronico__icontains=search)
    qs_docentes = qs_docentes.values('correo_electronico')
    
    qs_estudiantes = academico_models.Estudiante.objects.filter(
        activo=True, 
        correo_electronico__isnull=False
    ).exclude(correo_electronico__exact='')
    if search:
        qs_estudiantes = qs_estudiantes.filter(correo_electronico__icontains=search)
    qs_estudiantes = qs_estudiantes.values('correo_electronico')
    
    qs_representantes = academico_models.Representante.objects.filter(
        activo=True, 
        correo_electronico__isnull=False
    ).exclude(correo_electronico__exact='')
    if search:
        qs_representantes = qs_representantes.filter(correo_electronico__icontains=search)
    qs_representantes = qs_representantes.values('correo_electronico')
    
    combined_emails = qs_usuarios.union(
        qs_docentes, 
        qs_estudiantes, 
        qs_representantes
    )
    
    return combined_emails.order_by('correo_electronico')