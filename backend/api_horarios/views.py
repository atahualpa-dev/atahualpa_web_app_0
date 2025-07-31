from rest_framework import viewsets, filters, status
from .models import ActividadComplementaria
from .serializers import ActividadComplementariaSerializer
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from . import models
import api_academico.models as academico_models
from ortools.sat.python import cp_model 
import api_academico.extra_simple_serializers as academico_serializers
from rest_framework.views import APIView
from django.db import transaction
from . import serializers

class ActividadComplementariaViewSet(viewsets.ModelViewSet):
    queryset = ActividadComplementaria.objects.all().order_by('id')
    serializer_class = ActividadComplementariaSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['nombre']
    def get_queryset(self):
        return ActividadComplementaria.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs):
        actividad = self.get_object()
        actividad.nombre = f'{actividad.id}_{actividad.nombre}_deleted'
        actividad.activo = False
        actividad.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST'])
    def exists(self, request):
        nombre = request.data.get('nombre')
        actividad_id = request.data.get('actividad_id')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        qs = ActividadComplementaria.objects.filter(nombre=nombre, activo=True)
        if actividad_id:
            qs = qs.exclude(id=actividad_id)
        exists = qs.exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)
@api_view(['GET'])
@permission_classes([AllowAny])
def generar_horarios(request):
    logs = []
    model = cp_model.CpModel()
    
    # 1. OBTENCIÓN DE DATOS INICIALES
    logs.append("=== INICIO DE GENERACIÓN DE HORARIOS ===")
    
    # Obtener grados activos en periodo lectivo actual
    grados = academico_models.Grado.objects.filter(periodo_lectivo__en_curso=True, activo=True)
    logs.append(f"Grados activos encontrados: {grados.count()}")
    for grado in grados:
        logs.append(f" - {grado.curso.nombre} {grado.paralelo} ({grado.jornada.nombre})")

    # Obtener bloques horarios activos
    bloques_horarios = models.BloqueHorario.objects.filter(activo=True, jornada__activo=True)
    logs.append(f"\nBloques horarios activos: {bloques_horarios.count()}")
    
    # Agrupar bloques por día para verificación
    bloques_por_dia = {}
    for bloque in bloques_horarios:
        if bloque.dia not in bloques_por_dia:
            bloques_por_dia[bloque.dia] = []
        bloques_por_dia[bloque.dia].append(bloque)
    
    for dia, bloques in bloques_por_dia.items():
        logs.append(f" - {dia}: {len(bloques)} bloques")
    
    # Obtener docentes activos
    docentes = academico_models.Docente.objects.filter(activo=True)\
        .prefetch_related('funciones', 'especialidades')
    logs.append(f"\nDocentes activos: {docentes.count()}")
    
    for docente in docentes:
        funciones = [f.nombre for f in docente.funciones.all()]
        especialidades = [e.nombre for e in docente.especialidades.all()]
        logs.append(f" - {docente.primer_nombre} {docente.apellido_paterno}: Horario={docente.horario}, Funciones={funciones}, Especialidades={especialidades}")

    # 2. PREPARACIÓN DE PLANES DE ESTUDIO
    periodos_pedagogicos = {}
    planes_estudio = {
        grado.id: academico_models.PlanEstudio.objects.filter(curso=grado.curso, activo=True).first()
        for grado in grados
    }
    
    detalles_por_grado = {
        grado.id: academico_models.DetallePlanEstudio.objects.filter(
            plan_estudio=planes_estudio[grado.id], 
            asignatura__activo=True
        )
        for grado in grados if planes_estudio[grado.id]
    }
    
    asignaturas_dict = {}
    for detalles in detalles_por_grado.values():
        for detalle in detalles:
            asignatura = detalle.asignatura
            asignaturas_dict[asignatura.id] = asignatura
    
    logs.append(f"\nAsignaturas encontradas en planes de estudio: {len(asignaturas_dict)}")
    for grado_id, detalles in detalles_por_grado.items():
        grado = next(g for g in grados if g.id == grado_id)
        logs.append(f" - Grado {grado.curso.nombre} {grado.paralelo}: {len(detalles)} asignaturas")
        for detalle in detalles:
            logs.append(f"   * {detalle.asignatura.nombre}: {detalle.nro_periodos} periodos")

    # 3. FUNCIÓN DE VALIDACIÓN DE BLOQUES
    def bloque_valido_para_docente(docente, jornada_grado, bloque):
        # Verificar compatibilidad de horario
        if docente.horario == 'AMBOS':
            return True
        return (docente.horario.upper() == jornada_grado.nombre.upper() 
                and docente.horario.upper() == bloque.jornada.nombre.upper())

    # 4. CREACIÓN DE VARIABLES DE DECISIÓN
    logs.append("\n=== CREACIÓN DE VARIABLES ===")
    
    # Variable para controlar asignaciones
    asignaciones = {}
    
    # Variable para controlar carga docente
    cargas_docentes = {docente.id: 0 for docente in docentes}
    
    # Variable para controlar asignaciones por bloque-grado
    bloques_grado_asignados = {}
    
    for grado in grados:
        plan = planes_estudio.get(grado.id)
        if not plan:
            logs.append(f"ADVERTENCIA: Grado {grado.nombre} no tiene plan de estudio activo")
            continue
            
        jornada_grado = grado.jornada
        detalles_plan = detalles_por_grado.get(grado.id, [])
        
        for detalle in detalles_plan:
            asignatura = detalle.asignatura
            for docente in docentes:
                # Verificar si el docente es directivo (máx 6 horas)
                es_directivo = any(f.nombre.upper() == 'DIRECTIVO' for f in docente.funciones.all())
                
                # Verificar especialidad del docente
                tiene_especialidad = (
                    not asignatura.especialidad or  # Si la asignatura no requiere especialidad
                    any(esp.id == asignatura.especialidad.id for esp in docente.especialidades.all())
                )
                
                if not tiene_especialidad:
                    continue
                
                for bloque in bloques_horarios:
                    if not bloque_valido_para_docente(docente, jornada_grado, bloque):
                        continue
                    
                    # Crear clave única para la asignación
                    key = (docente.id, grado.id, asignatura.id, bloque.id)
                    var = model.NewBoolVar(f"asignacion_{key}")
                    asignaciones[key] = var
                    
                    # Inicializar control de bloques por grado
                    if (grado.id, bloque.id) not in bloques_grado_asignados:
                        bloques_grado_asignados[(grado.id, bloque.id)] = []
                    bloques_grado_asignados[(grado.id, bloque.id)].append(var)
    
    logs.append(f"Total de variables de asignación creadas: {len(asignaciones)}")
    
    # 5. RESTRICCIONES
    logs.append("\n=== APLICACIÓN DE RESTRICCIONES ===")
    
    # A. Cada asignatura debe cumplir con sus periodos requeridos
    for grado in grados:
        detalles = detalles_por_grado.get(grado.id, [])
        for detalle in detalles:
            asignatura = detalle.asignatura
            expr = []
            
            for docente in docentes:
                for bloque in bloques_horarios:
                    key = (docente.id, grado.id, asignatura.id, bloque.id)
                    if key in asignaciones:
                        expr.append(asignaciones[key])
            
            if not expr:
                logs.append(f"ERROR: No hay docentes disponibles para {asignatura.nombre} en {grado.curso.nombre} {grado.paralelo}")
            else:
                model.Add(sum(expr) == detalle.nro_periodos)
                logs.append(f" - Asignatura {asignatura.nombre} en {grado.curso.nombre} {grado.paralelo}: {detalle.nro_periodos} periodos requeridos, {len(expr)} opciones de asignación")

    # B. Ningún docente puede tener dos clases al mismo tiempo
    for docente in docentes:
        for bloque in bloques_horarios:
            expr = []
            
            for grado in grados:
                detalles = detalles_por_grado.get(grado.id, [])
                for detalle in detalles:
                    key = (docente.id, grado.id, detalle.asignatura.id, bloque.id)
                    if key in asignaciones:
                        expr.append(asignaciones[key])
            
            if expr:
                model.Add(sum(expr) <= 1)
    
    logs.append(f"Restricción: Ningún docente puede tener dos clases simultáneas - aplicada a {docentes.count()} docentes")

    # C. Cada bloque en cada grado debe tener exactamente una asignatura
    for (grado_id, bloque_id), vars in bloques_grado_asignados.items():
        if vars:
            model.Add(sum(vars) <= 1)
            
    # Asegurar que todos los docentes tengan al menos alguna asignación
    for docente in docentes:
        expr = []
        for key, var in asignaciones.items():
            if key[0] == docente.id:
                expr.append(var)
        if expr:
            model.Add(sum(expr) >= 20)  # Mínimo 20 periodos por docente
    
    logs.append(f"Restricción: Un bloque por grado debe tener exactamente una asignatura - aplicada a {len(bloques_grado_asignados)} combinaciones grado-bloque")

    # D. Límites de carga horaria docente
    MAX_PERIODOS_DOCENTES = 25
    MAX_PERIODOS_DIRECTIVOS = 6
    
    for docente in docentes:
        expr = []
        es_directivo = any(f.nombre.upper() == 'DIRECTIVO' for f in docente.funciones.all())
        
        for key, var in asignaciones.items():
            if key[0] == docente.id:
                expr.append(var)
        
        if expr:
            max_periodos = MAX_PERIODOS_DIRECTIVOS if es_directivo else MAX_PERIODOS_DOCENTES
            model.Add(sum(expr) <= max_periodos)
            
            # Registrar información de carga docente
            disponibilidad = sum(1 for k in asignaciones if k[0] == docente.id)
            logs.append(f" - Docente {docente.primer_nombre} {docente.apellido_paterno}: Máx {max_periodos} periodos, {disponibilidad} opciones disponibles")

    # 6. OPTIMIZACIÓN
    logs.append("\n=== OPTIMIZACIÓN ===")
    
    # Objetivo: Maximizar la asignación de periodos
    total_asignaciones = model.NewIntVar(0, len(asignaciones), "total_asignaciones")
    model.Add(total_asignaciones == sum(asignaciones.values()))
    model.Maximize(total_asignaciones)
    
    logs.append("Función objetivo: Maximizar el total de asignaciones")

    # 7. RESOLUCIÓN DEL MODELO
    logs.append("\n=== RESOLVIENDO MODELO ===")
    
    solver = cp_model.CpSolver()
    solver.parameters.log_search_progress = True
    solver.parameters.max_time_in_seconds = 300  # 5 minutos máximo
    solver_status = solver.Solve(model)
    
    # 8. PROCESAMIENTO DE RESULTADOS
    logs.append("\n=== RESULTADOS ===")
    
    if solver_status == cp_model.MODEL_INVALID:
        logs.append("Resultado: Modelo inválido")
        return Response({
            "status": "MODEL_INVALID",
            "logs": logs,
            "success": False}, status=status.HTTP_200_OK)
    elif solver_status == cp_model.INFEASIBLE:
        logs.append("Resultado: No se pudo generar un horario válido (modelo infactible)")
        logs.append("Posibles causas:")
        logs.append(" - No hay suficientes docentes para cubrir todas las asignaturas")
        logs.append(" - Conflictos en las restricciones (especialidades, horarios, etc.)")
        logs.append(" - Bloques horarios insuficientes para los periodos requeridos")
        return Response({
            "status": "INFEASIBLE", 
            "logs": logs, 
            "success": False}, status=status.HTTP_200_OK)

    if solver_status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        status_msg = "ÓPTIMO" if solver_status == cp_model.OPTIMAL else "FACTIBLE"
        logs.append(f"Resultado: Solución {status_msg} encontrada")
        logs.append(f"Tiempo de resolución: {solver.WallTime():.2f} segundos")
        logs.append(f"Asignaciones realizadas: {solver.ObjectiveValue()}")
        
        # Preparar datos para la respuesta
        docentes_dict = {d.id: d for d in docentes}
        grados_dict = {g.id: g for g in grados}
        bloques_horarios_dict = {b.id: b for b in bloques_horarios}
        
        # Estructuras para el resumen
        periodos_por_docente = {docente.id: 0 for docente in docentes}
        periodos_docentes_por_grado = {(d.id, g.id): 0 for d in docentes for g in grados}
        periodos_asignaturas_por_grado = {(d.id, g.id, a.id): 0 for d in docentes for g in grados for a in asignaturas_dict.values()}
        
        horarios_por_grado = {}
        
        # Procesar asignaciones
        for key, var in asignaciones.items():
            if solver.Value(var):
                docente_id, grado_id, asignatura_id, bloque_id = key
                docente = docentes_dict[docente_id]
                grado = grados_dict[grado_id]
                asignatura = asignaturas_dict[asignatura_id]
                bloque = bloques_horarios_dict[bloque_id]
                
                # Registrar en horarios por grado
                if grado_id not in horarios_por_grado:
                    horarios_por_grado[grado_id] = {
                        "detalle_grado": academico_serializers.GradoExtraSimpleSerializer(grado).data,
                        "horarios": []
                    }
                    
                horarios_por_grado[grado_id]["horarios"].append({
                    "docente": docente_id,
                    "bloque_horario": bloque_id,
                    "asignatura": asignatura_id,
                    "dia": bloque.dia,
                })
                
                # Actualizar resúmenes
                periodos_por_docente[docente_id] += 1
                periodos_docentes_por_grado[(docente_id, grado_id)] += 1
                periodos_asignaturas_por_grado[(docente_id, grado_id, asignatura_id)] += 1

        # Preparar resumen de carga docente
        resumen_docentes = []
        for docente_id, total_periodos in periodos_por_docente.items():
            docente = docentes_dict[docente_id]
            es_directivo = any(f.nombre.upper() == 'DIRECTIVO' for f in docente.funciones.all())
            max_permitido = MAX_PERIODOS_DIRECTIVOS if es_directivo else MAX_PERIODOS_DOCENTES
            
            resumen_docentes.append({
                "docente_id": docente.id,
                "docente_nombre": f"{docente.primer_nombre} {docente.apellido_paterno}",
                "total_periodos": total_periodos,
                "max_permitido": max_permitido,
                "es_directivo": es_directivo
            })
            
            logs.append(f" - Docente {docente.primer_nombre} {docente.apellido_paterno}: {total_periodos}/{max_permitido} periodos")

        # Resumen por docente y grado
        resumen_docentes_grado = {}
        for key, total in periodos_docentes_por_grado.items():
            if total == 0:
                continue
                
            docente_id, grado_id = key
            docente = docentes_dict[docente_id]
            grado = grados_dict[grado_id]
            
            if docente_id not in resumen_docentes_grado:
                resumen_docentes_grado[docente_id] = {
                    "docente": academico_serializers.DocenteExtraSimpleSerializer(docente).data,
                    "grados": {}
                }
                
            resumen_docentes_grado[docente_id]["grados"][grado_id] = {
                "detalle_grado": academico_serializers.GradoExtraSimpleSerializer(grado).data,
                "total_periodos": total,
                "asignaturas": []
            }
            
            # Agregar asignaturas
            asignaturas = [
                a for a in asignaturas_dict.values()
                if periodos_asignaturas_por_grado.get((docente_id, grado_id, a.id), 0) > 0
            ]
            
            for a in asignaturas:
                resumen_docentes_grado[docente_id]["grados"][grado_id]["asignaturas"].append({
                    "asignatura": academico_serializers.AsignaturaExtraSimpleSerializer(a).data,
                    "total_periodos": periodos_asignaturas_por_grado[(docente_id, grado_id, a.id)]
                })

        # Verificar horas huecas
        for grado_id, data in horarios_por_grado.items():
            bloques_asignados = set()
            total_bloques = sum(1 for b in bloques_horarios if b.jornada.id == grados_dict[grado_id].jornada.id)
            
            for horario in data["horarios"]:
                bloques_asignados.add(horario["bloque_horario"])
            
            if len(bloques_asignados) < total_bloques:
                logs.append(f"ADVERTENCIA: Grado {grados_dict[grado_id].curso.nombre} {grados_dict[grado_id].paralelo} tiene {total_bloques - len(bloques_asignados)} bloques sin asignar")

        return Response({
            "resumen_docentes": resumen_docentes,
            "horarios_por_grado": horarios_por_grado,
            "periodos_docentes_por_grado": resumen_docentes_grado,
            "status": "OK",
            "success": True,
            "logs": logs
        }, status=status.HTTP_200_OK)
    else:
        logs.append("Error: El modelo no alcanzó una solución óptima.")
        return Response({
            "status": "NO_OPTIMAL", 
            "success": False, 
            "logs": logs
        }, status=status.HTTP_400_BAD_REQUEST)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def exists_horario_distributivo(request):
    verify_periodos_pedagogicos_docentes = models.PeriodoPedagogicoDocente.objects.filter(periodo_lectivo__en_curso=True).exists()
    return Response({"exists": verify_periodos_pedagogicos_docentes}, status=status.HTTP_200_OK)

class GuardarHorariosView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        periodos_docentes_por_grado:dict = request.data.get("periodos_docentes_por_grado", {})
        horarios_por_grado:dict = request.data.get("horarios_por_grado", {})
        if not periodos_docentes_por_grado or not horarios_por_grado:
            return Response({"error": "Faltan datos", "success": False}, status=status.HTTP_400_BAD_REQUEST)
        try:
            with transaction.atomic():
                existe_periodo_lectivo = academico_models.PeriodoLectivo.objects.filter(en_curso=True, eliminado=False).exists()
                if not existe_periodo_lectivo:
                    return Response({"error": "No hay un periodo lectivo en curso.", "success": False}, status=status.HTTP_400_BAD_REQUEST)
                periodo_lectivo = academico_models.PeriodoLectivo.objects.get(en_curso=True, eliminado=False)
                models.Horario.objects.filter(periodo_lectivo=periodo_lectivo).delete()
                models.PeriodoPedagogicoDocente.objects.filter(periodo_lectivo=periodo_lectivo).delete()
                models.Horario.objects.filter(periodo_lectivo=periodo_lectivo).delete()
                #REGISTROS EN TABLA DE PERIODOS_PEDAGOGICOS_DOCENTES
                registros_periodos_pedagogicos_docentes = []
                for docente_data in periodos_docentes_por_grado.values():
                    docente_id = docente_data["docente"]["id"]
                    docente = academico_models.Docente.objects.get(id=docente_id)
                    for grado_id, grado_data in docente_data["grados"].items():
                        grado = academico_models.Grado.objects.get(id=grado_id)
                        for asignatura_data in grado_data["asignaturas"]:
                            asignatura_id = asignatura_data["asignatura"]["id"]
                            asignatura = academico_models.Asignatura.objects.get(id=asignatura_id)
                            total_periodos = asignatura_data["total_periodos"]
                            registros_periodos_pedagogicos_docentes.append(
                                models.PeriodoPedagogicoDocente(
                                docente=docente,
                                periodo_lectivo=periodo_lectivo,
                                asignatura=asignatura,
                                grado=grado,
                                nro_periodos=total_periodos,
                                especialidad=asignatura.especialidad
                            ))
                models.PeriodoPedagogicoDocente.objects.bulk_create(
                    registros_periodos_pedagogicos_docentes, batch_size=100)
                
                #REGISTRO EN TABLA DE HORARIOS
                registros_horarios = []
                for grado_data in horarios_por_grado.values():
                    grado_id = grado_data["detalle_grado"]["id"]
                    grado = academico_models.Grado.objects.get(id=grado_id)
                    for horario_data in grado_data["horarios"]:
                        docente_id = horario_data["docente"]
                        bloque_horario_id = horario_data["bloque_horario"]
                        asignatura_id = horario_data["asignatura"]
                        docente = academico_models.Docente.objects.get(id=docente_id)
                        bloque_horario = models.BloqueHorario.objects.get(id=bloque_horario_id)
                        asignatura = academico_models.Asignatura.objects.get(id=asignatura_id)
                        registros_horarios.append(
                            models.Horario(
                                docente=docente,
                                bloque_horario=bloque_horario,
                                asignatura=asignatura,
                                grado=grado,
                                periodo_lectivo=periodo_lectivo
                            )
                        )
                models.Horario.objects.bulk_create(registros_horarios, batch_size=100)
                
            return Response({
                "success": True,
                "registros_periodos_pedagogicos_docentes_guardados": len(registros_periodos_pedagogicos_docentes),
                "registros_horarios_guardados": len(registros_horarios)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e), "success": False}, status=status.HTTP_400_BAD_REQUEST)
        
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def borrar_horarios(request, periodo_lectivo_id):
    existe_periodo_lectivo = academico_models.PeriodoLectivo.objects.filter(id=periodo_lectivo_id, en_curso=True, eliminado=False).exists()
    if not existe_periodo_lectivo:
        return Response({"error": "El periodo lectivo no existe o no está activo", "success": False}, status=status.HTTP_400_BAD_REQUEST)
    try:
        with transaction.atomic():
            periodo_lectivo = academico_models.PeriodoLectivo.objects.get(id=periodo_lectivo_id)
            models.Horario.objects.filter(periodo_lectivo=periodo_lectivo).delete()
            models.PeriodoPedagogicoDocente.objects.filter(periodo_lectivo=periodo_lectivo).delete()
            return Response({"success": True}, status=status.HTTP_204_NO_CONTENT)
    except Exception as e:
        return Response({"error": str(e), "success": False}, status=status.HTTP_400_BAD_REQUEST)
    
    
# Endpoint para que el docente autenticado vea su propio horario
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def horario_docente(request):
    user = request.user
    try:
        docente = academico_models.Docente.objects.get(usuario=user, activo=True)
    except academico_models.Docente.DoesNotExist:
        return Response({"error": "No existe un docente asociado a este usuario."}, status=status.HTTP_404_NOT_FOUND)

    try:
        periodo_lectivo = academico_models.PeriodoLectivo.objects.get(en_curso=True, eliminado=False)
    except academico_models.PeriodoLectivo.DoesNotExist:
        return Response({"error": "No hay un periodo lectivo en curso."}, status=status.HTTP_404_NOT_FOUND)

    horarios = models.Horario.objects.filter(docente=docente, periodo_lectivo=periodo_lectivo)
    data = []
    for h in horarios:
        bloque = h.bloque_horario
        asignatura = h.asignatura
        grado = h.grado
        data.append({
            "bloque_horario": {
                "id": bloque.id,
                "dia": bloque.dia,
                "hora_inicio": bloque.hora_inicio.strftime('%H:%M'),
                "hora_fin": bloque.hora_fin.strftime('%H:%M'),
                "jornada": str(bloque.jornada),
                "descripcion": f"{bloque.dia} {bloque.hora_inicio.strftime('%H:%M')} - {bloque.hora_fin.strftime('%H:%M')} ({bloque.jornada})"
            },
            "asignatura": {
                "id": asignatura.id,
                "nombre": asignatura.nombre
            },
            "grado": {
                "id": grado.id,
                "curso": str(grado.curso),
                "paralelo": grado.paralelo,
                "periodo": str(grado.periodo_lectivo),
                "descripcion": f"{grado.curso} {grado.paralelo} ({grado.periodo_lectivo})"
            }
        })
    return Response({"horario": data}, status=status.HTTP_200_OK)
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_horario_actual(request):
    try:
        periodo_lectivo = academico_models.PeriodoLectivo.objects.get(en_curso=True, eliminado=False)
        horarios = models.Horario.objects.filter(periodo_lectivo=periodo_lectivo)
        periodos_pedagogicos_docentes = models.PeriodoPedagogicoDocente.objects.filter(periodo_lectivo=periodo_lectivo)
        if not horarios or not periodos_pedagogicos_docentes:
            return Response({"error": "No hay horarios o periodos pedagogicos docentes para el periodo lectivo en curso", "success": False}, 
                            status=status.HTTP_400_BAD_REQUEST)
    except academico_models.PeriodoLectivo.DoesNotExist:
        return Response({"error": "No hay un periodo lectivo en curso", "success": False}, 
                        status=status.HTTP_400_BAD_REQUEST)
    # Preparar estructuras de datos
    horarios_por_grado = {}
    periodos_docentes_por_grado = {}
    # Obtener datos necesarios
    grados = academico_models.Grado.objects.filter(periodo_lectivo=periodo_lectivo, activo=True)
    docentes = academico_models.Docente.objects.filter(activo=True)
    asignaturas = academico_models.Asignatura.objects.filter(activo=True) 
    # Serializadores para reutilizar
    grado_serializer = academico_serializers.GradoExtraSimpleSerializer
    docente_serializer = academico_serializers.DocenteExtraSimpleSerializer
    asignatura_serializer = academico_serializers.AsignaturaExtraSimpleSerializer
    # 1. Construir horarios por grado
    for grado in grados:
        horarios = models.Horario.objects.filter(grado=grado, periodo_lectivo=periodo_lectivo)
        horarios_por_grado[grado.id] = {
            "detalle_grado": grado_serializer(grado).data,
            "horarios": [
                {
                    "docente": horario.docente.id,
                    "bloque_horario": horario.bloque_horario.id,
                    "asignatura": horario.asignatura.id,
                    "dia": horario.bloque_horario.dia
                } 
                for horario in horarios
            ]
        }
    # 2. Construir periodos pedagógicos por docente
    periodos_pedagogicos = models.PeriodoPedagogicoDocente.objects.filter(
        periodo_lectivo=periodo_lectivo
    ).select_related('docente', 'grado', 'asignatura')
    # Agrupar por docente primero
    for docente in docentes:
        periodos_docente = periodos_pedagogicos.filter(docente=docente)
        if not periodos_docente.exists():
            continue
        periodos_docentes_por_grado[docente.id] = {
            "docente": docente_serializer(docente).data,
            "grados": {}
        }
        # Agrupar por grado para este docente
        grados_docente = {p.grado for p in periodos_docente}
        for grado in grados_docente:
            periodos_grado = periodos_docente.filter(grado=grado)
            periodos_docentes_por_grado[docente.id]["grados"][grado.id] = {
                "detalle_grado": grado_serializer(grado).data,
                "asignaturas": [],
                "total_periodos": 0
            }
            # Agregar asignaturas para este grado
            for periodo in periodos_grado:
                periodos_docentes_por_grado[docente.id]["grados"][grado.id]["asignaturas"].append({
                    "asignatura": asignatura_serializer(periodo.asignatura).data,
                    "total_periodos": periodo.nro_periodos
                })
                periodos_docentes_por_grado[docente.id]["grados"][grado.id]["total_periodos"] += periodo.nro_periodos
    return Response({
        "horarios_por_grado": horarios_por_grado, 
        "periodos_docentes_por_grado": periodos_docentes_por_grado
    }, status=status.HTTP_200_OK)
    

class BloquesHorariosView(APIView):
    def get(self, request, format=None):
        bloques_horarios = models.BloqueHorario.objects.filter(activo=True).order_by('dia').order_by('hora_inicio')
        if not bloques_horarios.exists():
            return Response({"error": "No hay bloques horarios activos", "success": False}, 
                            status=status.HTTP_400_BAD_REQUEST)
        serializer = serializers.BloqueHorarioSerializer(instance=bloques_horarios, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
        