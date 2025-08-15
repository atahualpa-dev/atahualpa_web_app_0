from rest_framework.response import Response
from . import serializers
from . import models
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.decorators import permission_classes
from rest_framework import viewsets
from rest_framework import filters
from django.db import models as models_dj
from . import simple_serializers
from . import extra_simple_serializers
import api_horarios.models as horarios_models
import api_horarios.serializers as horarios_serializers

class RelacionLaboralViewSet(viewsets.ModelViewSet):
    queryset = models.RelacionLaboral.objects.all().order_by('id')
    serializer_class = serializers.RelacionLaboralSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        return models.RelacionLaboral.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs): #SOFT-DELETE
        relacion_laboral = self.get_object()
        relacion_laboral.nombre = f'{relacion_laboral.id}_{relacion_laboral.nombre}_deleted'
        relacion_laboral.activo = False
        relacion_laboral.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST']) #endpoint personalizado
    def exists(self, request):
        nombre = request.data.get('nombre')
        relacion_laboral_id = request.data.get('relacion_laboral_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.RelacionLaboral.objects.filter(nombre=nombre, activo=True)
        if relacion_laboral_id:
            qs = qs.exclude(id=relacion_laboral_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)

class FuncionViewSet(viewsets.ModelViewSet):
    queryset = models.Funcion.objects.all().order_by('id')
    serializer_class = serializers.FuncionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        return models.Funcion.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        funcion = self.get_object()
        funcion.nombre = f'{funcion.id}_{funcion.nombre}_deleted'
        funcion.activo = False
        funcion.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        funcion_id = request.data.get('funcion_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Funcion.objects.filter(nombre=nombre, activo=True)
        if funcion_id:
            qs = qs.exclude(id=funcion_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class EspecialidadViewSet(viewsets.ModelViewSet):
    queryset = models.Especialidad.objects.all().order_by('id')
    serializer_class = serializers.EspecialidadSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        return models.Especialidad.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        especialidad = self.get_object()
        especialidad.nombre = f'{especialidad.id}_{especialidad.nombre}_deleted'
        especialidad.activo = False
        especialidad.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        especialidad_id = request.data.get('especialidad_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Especialidad.objects.filter(nombre=nombre, activo=True)
        if especialidad_id:
            qs = qs.exclude(id=especialidad_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class DocenteViewSet(viewsets.ModelViewSet):
    queryset = models.Docente.objects.all().order_by('id')
    serializer_class = serializers.DocenteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['cedula', 'correo_electronico', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno']
    def get_queryset(self):
        return models.Docente.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        docente = self.get_object()
        docente.cedula = f'{docente.id}_{docente.cedula}_deleted'
        docente.correo_electronico = f'{docente.id}_{docente.correo_electronico}_deleted'
        docente.activo = False
        docente.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        cedula = request.data.get('cedula')
        docente_id = request.data.get('docente_id')
        if not cedula:
            return Response({'error': 'La cedula es requerida.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Docente.objects.filter(cedula=cedula, activo=True)
        if docente_id:
            qs = qs.exclude(id=docente_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    @action(detail=False, methods=['POST'])
    def get_docentes_by_ids(self, request):
        docente_ids = request.data.get('docente_ids')
        if not docente_ids:
            return Response({'error': 'Los ids de los docentes son requeridos.'}, status=status.HTTP_400_BAD_REQUEST)
        docentes = models.Docente.objects.filter(id__in=docente_ids)
        serializer = extra_simple_serializers.DocenteExtraSimpleSerializer(docentes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class PeriodoLectivoViewSet(viewsets.ModelViewSet):
    queryset = models.PeriodoLectivo.objects.all().order_by('id')
    serializer_class = serializers.PeriodoLectivoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre', 'inicio', 'finalizacion']
    def get_queryset(self):
        return models.PeriodoLectivo.objects.filter(eliminado=False)
    def perform_create(self, serializer):
        models.PeriodoLectivo.objects.filter(eliminado=False).update(en_curso=False)
        serializer.save(en_curso=True)
    def destroy(self, request, *args, **kwargs):
        periodo_lectivo = self.get_object()
        periodo_lectivo.nombre = f'{periodo_lectivo.id}_{periodo_lectivo.nombre}_deleted'
        periodo_lectivo.eliminado = True
        periodo_lectivo.en_curso = False
        periodo_lectivo.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        periodo_lectivo_id = request.data.get('periodo_lectivo_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.PeriodoLectivo.objects.filter(nombre=nombre, eliminado=False)
        if periodo_lectivo_id:
            qs = qs.exclude(pk=periodo_lectivo_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    @action(detail=False, methods=['POST'])
    def set_current_periodo(self, request):
        id = request.data.get('id')
        if not id:
            return Response({'error': 'El id es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            periodo_lectivo = models.PeriodoLectivo.objects.get(pk=id, eliminado=False)
        except models.PeriodoLectivo.DoesNotExist:
            return Response({'error': 'El periodo lectivo no existe.'}, status=status.HTTP_404_NOT_FOUND)
        models.PeriodoLectivo.objects.filter(eliminado=False).update(en_curso=False)
        periodo_lectivo.en_curso = True
        periodo_lectivo.save()
        return Response({'success': 'Periodo marcado como en curso'}, status=status.HTTP_200_OK)
    @action(detail=False, methods=['GET'])
    def get_current_periodo(self, request):
        periodo_lectivo = models.PeriodoLectivo.objects.filter(eliminado=False, en_curso=True).first()
        if not periodo_lectivo:
            return Response({'error': 'No hay un periodo lectivo en curso.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.get_serializer(instance=periodo_lectivo)
        return Response({'periodo_lectivo': serializer.data}, status=status.HTTP_200_OK)
    @action(detail=True, methods=['POST'])
    def end_periodo(self, request, *args, **kwargs):
        periodo = self.get_object()
        periodo.en_curso = False
        periodo.save()
        return Response({'success:' : True},status=status.HTTP_200_OK)

class JornadaViewSet(viewsets.ModelViewSet):
    queryset = models.Jornada.objects.all().order_by('id')
    serializer_class = serializers.JornadaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        return models.Jornada.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        jornada = self.get_object()
        jornada.nombre = f'{jornada.id}_{jornada.nombre}_deleted'
        jornada.activo = False
        jornada.save()
        horarios_models.BloqueHorario.objects.filter(jornada=jornada).update(activo=False)
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        jornada_id = request.data.get('jornada_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Jornada.objects.filter(nombre=nombre, activo=True)
        if jornada_id:
            qs = qs.exclude(id=jornada_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class CursoViewSet(viewsets.ModelViewSet):
    queryset = models.Curso.objects.all().order_by('id')
    serializer_class = serializers.CursoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        queryset = models.Curso.objects.filter(activo=True)
        exclude_with_plan = self.request.query_params.get('exclude_with_plan')
        if exclude_with_plan == 'true':
            queryset = queryset.annotate(
                plan_exists = models_dj.Exists(models.PlanEstudio.objects.filter(
                    curso=models_dj.OuterRef('pk'),
                    activo=True
                ))
            ).filter(plan_exists=False)
        return queryset
    def destroy(self, request, *args, **kwargs):
        curso = self.get_object()
        curso.nombre = f'{curso.id}_{curso.nombre}_deleted'
        curso.activo = False
        curso.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        curso_id = request.data.get('curso_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Curso.objects.filter(nombre=nombre, activo=True)
        if curso_id:
            qs = qs.exclude(id=curso_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class GradoViewSet(viewsets.ModelViewSet):
    queryset = models.Grado.objects.all().order_by ('id')
    serializer_class = serializers.GradoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['curso__nombre']
    def get_queryset(self):
        return models.Grado.objects.filter(activo=True, 
                                            periodo_lectivo__eliminado=False, 
                                            periodo_lectivo__en_curso=True)
    def destroy(self, request, *args, **kwargs):
        grado = self.get_object()
        grado.activo = False
        grado.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=False, methods=['POST'])
    def get_grados_by_periodo(self, request):
        periodo_lectivo_id = request.data.get('periodo_lectivo_id')
        if not periodo_lectivo_id:
            return Response({'error': 'El ID del periodo lectivo es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        grados = models.Grado.objects.filter(periodo_lectivo_id=periodo_lectivo_id, activo=True)
        if not grados:
            return Response({'error': 'No hay grados para el periodo lectivo.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = simple_serializers.GradoSimpleSerializer(grados,many=True)
        return Response({'grados': serializer.data}, status=status.HTTP_200_OK)

class DetalleGradoViewSet(viewsets.ModelViewSet):
    queryset = models.DetalleGrado.objects.filter(
        grado__periodo_lectivo__eliminado=False, 
        grado__periodo_lectivo__en_curso=True,
        grado__activo=True
    ).order_by('id')
    serializer_class = serializers.DetalleGradoSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['POST'])
    def delete_detalles_by_grado(self, request):
        grado_id = request.data.get('grado_id')
        if not grado_id:
            return Response({'error': 'El ID del grado es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        detalles = models.DetalleGrado.objects.filter(grado_id=grado_id)
        detalles.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class RepresentanteViewSet(viewsets.ModelViewSet):
    queryset = models.Representante.objects.all().order_by('id')
    serializer_class = serializers.RepresentanteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['cedula', 'correo_electronico', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno']
    def get_queryset(self):
        return models.Representante.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        representante = self.get_object()
        representante.cedula = f'{representante.id}_{representante.cedula}_deleted'
        representante.correo_electronico = f'{representante.id}_{representante.correo_electronico}_deleted'
        representante.activo = False
        representante.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        cedula = request.data.get('cedula')
        representante_id = request.data.get('representante_id')
        if not cedula:
            return Response({'error': 'La cedula es requerida.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Representante.objects.filter(cedula=cedula, activo=True)
        if representante_id:
            qs = qs.exclude(id=representante_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    
class EstudianteViewSet(viewsets.ModelViewSet):
    queryset = models.Estudiante.objects.all().order_by('id')
    serializer_class = serializers.EstudianteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['cedula', 'correo_electronico', 'primer_nombre', 'segundo_nombre', 'apellido_paterno', 'apellido_materno']
    def get_queryset(self):
        return models.Estudiante.objects.filter(activo=True)
    def destroy (self, request, *args, **kwargs):
        estudiante = self.get_object()
        estudiante.cedula = f'{estudiante.id}_{estudiante.cedula}_deleted'
        estudiante.correo_electronico = f'{estudiante.id}_{estudiante.correo_electronico}_deleted'
        estudiante.activo = False
        estudiante.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        cedula = request.data.get('cedula')
        estudiante_id = request.data.get('estudiante_id')
        if not cedula:
            return Response({'error': 'La cedula es requerida.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Estudiante.objects.filter(cedula=cedula, activo=True)
        if estudiante_id:
            qs = qs.exclude(id=estudiante_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)

class AsignaturaViewSet(viewsets.ModelViewSet):
    queryset = models.Asignatura.objects.all().order_by('id')
    serializer_class = serializers.AsignaturaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        queryset = models.Asignatura.objects.filter(activo=True)
        exclude_optativas = self.request.query_params.get('exclude_optativas')
        exclude_tecnicas = self.request.query_params.get('exclude_tecnicas')
        if exclude_optativas == 'true':
            queryset = queryset.filter(es_optativa=False)
        if exclude_tecnicas == 'true':
            queryset = queryset.filter(es_tecnica=False)
        return queryset
    def destroy(self, request, *args, **kwargs):
        asignatura = self.get_object()
        asignatura.nombre = f"{asignatura.id}_{asignatura.nombre}_deleted"
        asignatura.activo = False
        asignatura.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        asignatura_id = request.data.get('asignatura_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = models.Asignatura.objects.filter(nombre=nombre, activo=True)
        if asignatura_id:
            qs = qs.exclude(id=asignatura_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
    @action(detail=False, methods=['POST'])
    def get_asignaturas_by_ids(self, request):
        asignatura_ids = request.data.get('asignatura_ids')
        if not asignatura_ids:
            return Response({'error': 'Los ids de las asignaturas son requeridos.'}, status=status.HTTP_400_BAD_REQUEST)
        asignaturas = models.Asignatura.objects.filter(id__in=asignatura_ids)
        serializer = extra_simple_serializers.AsignaturaExtraSimpleSerializer(asignaturas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
class PlanEstudioViewSet(viewsets.ModelViewSet):
    queryset = models.PlanEstudio.objects.all().order_by('id')
    serializer_class = serializers.PlanEstudioSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['curso__nombre']
    def get_queryset(self):
        return models.PlanEstudio.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        plan = self.get_object()
        plan.activo = False
        plan.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class DetallePlanEstudioViewSet(viewsets.ModelViewSet):
    queryset = models.DetallePlanEstudio.objects.all().order_by('id')
    serializer_class = serializers.DetallePlanEstudioSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return models.DetallePlanEstudio.objects.filter(asignatura__activo=True, plan_estudio__activo=True)
    @action(detail=False, methods=['POST'])
    def delete_detalles_by_plan(self, request):
        plan_estudio_id = request.data.get('plan_estudio')
        if not plan_estudio_id:
            return Response({'error': 'El ID del plan de estudio es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        detalles = models.DetallePlanEstudio.objects.filter(plan_estudio_id=plan_estudio_id)
        detalles.delete()
        return Response({'message': 'Detalles eliminados exitosamente'}, status=status.HTTP_204_NO_CONTENT)
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def guardar_bloques_horarios_jornada(request):
    bloques_horarios = request.data.get('bloques_horarios', [])
    jornada_id = request.data.get('jornada')
    if not jornada_id:
        return Response({'error': 'La jornada es requerida.'}, status=status.HTTP_400_BAD_REQUEST)
    if not isinstance(bloques_horarios, list) or not bloques_horarios:
        return Response({'error': 'Debe enviar una lista de bloques horarios.'}, status=status.HTTP_400_BAD_REQUEST)
    serializer = horarios_serializers.BloqueHorarioSerializer(data=bloques_horarios, many=True)
    if not serializer.is_valid():
        return Response({'error': 'Los bloques horarios no son válidos.'}, status=status.HTTP_400_BAD_REQUEST)
    horarios_models.BloqueHorario.objects.filter(jornada = jornada_id).update(activo = False)
    resultado = []
    #bloques_horarios = serializer.save()
    for bloque_data in serializer.validated_data:
        bloque_existente = horarios_models.BloqueHorario.objects.filter(
            jornada_id=jornada_id,
            dia=bloque_data['dia'],
            hora_inicio=bloque_data['hora_inicio'],
            hora_fin=bloque_data['hora_fin']
        ).first()
        if bloque_existente:
            bloque_existente.activo = True
            bloque_existente.save()
            resultado.append(bloque_existente)
        else:
            nuevo_bloque = horarios_models.BloqueHorario.objects.create(
                jornada_id=jornada_id,
                dia=bloque_data['dia'],
                hora_inicio=bloque_data['hora_inicio'],
                hora_fin=bloque_data['hora_fin'],
                activo =True
            )
            resultado.append(nuevo_bloque)
    response_data = horarios_serializers.BloqueHorarioSerializer(resultado, many=True).data
    return Response({'bloques_horarios': response_data}, status=status.HTTP_200_OK)

# ------------------ ASISTENCIA VIEWSET ------------------
from rest_framework.permissions import BasePermission

class IsDocenteOrAdmin(BasePermission):
    def has_permission(self, request, view):
        is_docente = models.Docente.objects.filter(usuario=request.user).exists()
        is_admin = request.user.is_staff
        return request.user.is_authenticated and (is_docente or is_admin)

class IsAdminOnly(BasePermission):
    def has_permission(self, request, view):
        es_admin = request.user.is_authenticated and (
            request.user.is_staff or
            request.user.groups.filter(name__iexact='administrativo').exists()
        )
        return es_admin

class AsistenciaViewSet(viewsets.ModelViewSet):
    queryset = models.Asistencia.objects.all().order_by('-fecha', 'bloque_horario')
    serializer_class = serializers.AsistenciaSerializer
    permission_classes = [IsAuthenticated, IsDocenteOrAdmin]
    filter_backends = [filters.SearchFilter]
    search_fields = ['fecha', 'docente__id', 'asignatura__id', 'bloque_horario__id', 'estudiante__id']

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated, IsAdminOnly])
    def faltas_atrasos(self, request):
        """
        Devuelve registros de asistencia con estado 'ausente' o 'atraso' y justificación vacía o nula.
        Permite filtrar por fecha, curso, asignatura, estudiante, etc.
        """
        from .serializers import AsistenciaFaltaAtrasoSerializer
        queryset = models.Asistencia.objects.filter(
            estado__in=['ausente', 'atraso'],
        ).filter(
            models_dj.Q(justificacion__isnull=True) | models_dj.Q(justificacion='')
        ).select_related('estudiante', 'asignatura')
        # Filtros opcionales
        fecha = request.query_params.get('fecha')
        asignatura_id = request.query_params.get('asignatura')
        bloque_id = request.query_params.get('bloque_horario')
        estudiante_id = request.query_params.get('estudiante')
        if fecha:
            queryset = queryset.filter(fecha=fecha)
        if asignatura_id:
            queryset = queryset.filter(asignatura_id=asignatura_id)
        if bloque_id:
            queryset = queryset.filter(bloque_horario_id=bloque_id)
        if estudiante_id:
            queryset = queryset.filter(estudiante_id=estudiante_id)
        serializer = AsistenciaFaltaAtrasoSerializer(queryset, many=True)
        return Response(serializer.data)

    def get_queryset(self):
        queryset = models.Asistencia.objects.all()
        # Filtros por query params
        fecha = self.request.query_params.get('fecha')
        bloque_id = self.request.query_params.get('bloque_horario')
        docente_id = self.request.query_params.get('docente')
        asignatura_id = self.request.query_params.get('asignatura')
        if fecha:
            queryset = queryset.filter(fecha=fecha)
        if bloque_id:
            queryset = queryset.filter(bloque_horario_id=bloque_id)
        if docente_id:
            queryset = queryset.filter(docente_id=docente_id)
        if asignatura_id:
            queryset = queryset.filter(asignatura_id=asignatura_id)
        return queryset

    def create(self, request, *args, **kwargs):
        # Validar que el usuario sea docente y solo pueda registrar en sus bloques
        is_docente = models.Docente.objects.filter(usuario=request.user).exists()
        if not is_docente:
            return Response({'error': 'Solo los docentes pueden registrar asistencia.'}, status=status.HTTP_403_FORBIDDEN)
        docente = models.Docente.objects.filter(usuario=request.user).first()
        if not docente:
            return Response({'error': 'Docente no encontrado.'}, status=status.HTTP_403_FORBIDDEN)
        # Validar que el bloque pertenece al docente
        bloque_id = request.data.get('bloque_horario')
        asignatura_id = request.data.get('asignatura')
        from api_horarios.models import Horario
        if not Horario.objects.filter(docente=docente, bloque_horario_id=bloque_id, asignatura_id=asignatura_id).exists():
            return Response({'error': 'No tiene permiso para registrar asistencia en este bloque/asignatura.'}, status=status.HTTP_403_FORBIDDEN)
        # Validar fecha (puedes agregar tolerancia aquí)
        # ...
        return super().create(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        # Solo administrativos pueden justificar
        es_admin = request.user.is_staff or request.user.groups.filter(name__iexact='administrativo').exists()
        if not es_admin:
            return Response({'error': 'Solo administrativos pueden justificar.'}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        # Solo administrativos pueden justificar
        es_admin = request.user.is_staff or request.user.groups.filter(name__iexact='administrativo').exists()
        if not es_admin:
            return Response({'error': 'Solo administrativos pueden justificar.'}, status=status.HTTP_403_FORBIDDEN)
        return super().partial_update(request, *args, **kwargs)