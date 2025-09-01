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
    
    # Obtener datos iniciales
    grados = academico_models.Grado.objects.filter(periodo_lectivo__en_curso=True, activo=True)
    bloques_horarios = models.BloqueHorario.objects.filter(activo=True, jornada__activo=True).order_by("?")
    docentes = academico_models.Docente.objects.filter(activo=True).prefetch_related('funciones', 'especialidades', 'asignaturas')
    
    logs.append(f"Grados encontrados: {grados.count()}")
    logs.append(f"Docentes encontrados: {docentes.count()}")
    
    import random
    docentes = list(docentes)
    random.shuffle(docentes)
    grados = list(grados)
    random.shuffle(grados)
    
    # Preparar estructuras de datos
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
    
    docentes_dict = {d.id: d for d in docentes}
    grados_dict = {g.id: g for g in grados}
    bloques_horarios_dict = {b.id: b for b in bloques_horarios}
    asignaturas_dict = {}
    
    for detalles in detalles_por_grado.values():
        for detalle in detalles:
            asignaturas_dict[detalle.asignatura.id] = detalle.asignatura

    # Verificar docentes calificados para cada asignatura
    for grado_id, detalles in detalles_por_grado.items():
        for detalle in detalles:
            asignatura = detalle.asignatura
            docentes_calificados = [
                d for d in docentes 
                if ((d.asignaturas.exists() and 
                    d.asignaturas.filter(id=asignatura.id).exists()))
            ]
            if not docentes_calificados:
                logs.append(f"Advertencia: No hay docentes calificados para la asignatura {asignatura.nombre} en grado {grados_dict[grado_id].curso.nombre} - {grados_dict[grado_id].paralelo}")
    
    logs.append(f"Asignaturas encontradas: {len(asignaturas_dict)}")
    
    for grado_id, detalles in detalles_por_grado.items():
        grado = grados_dict.get(grado_id)
        logs.append(f"Grado {grado.curso.nombre} - {grado.paralelo} tiene {len(detalles)} asignaturas en el plan estudio.")

    def bloque_valido_para_docente(docente, jornada_grado, bloque):
        if docente.horario == 'AMBOS':
            return True
        if not docente.horario or not jornada_grado.categoria or not bloque.jornada.categoria:
            return False
        return (docente.horario.upper() == jornada_grado.categoria.upper()
                and docente.horario.upper() == bloque.jornada.categoria.upper())

    # Definir variables del modelo
    periodos_pedagogicos = {}
    bloques_usados = {} 
    
    for grado in grados:
        plan = planes_estudio.get(grado.id)
        if not plan:
            logs.append(f"Warning: Grado {grado.nombre} no tiene un plan de estudio activo")
            continue
            
        detalles_plan = detalles_por_grado.get(grado.id, [])
        jornada_grado = grado.jornada
        
        for bloque in bloques_horarios.filter(jornada=jornada_grado):
            bloques_usados[(grado.id, bloque.id)] = model.NewBoolVar(f"bloque_usado_{grado.id}_{bloque.id}")
            
        for detalle in detalles_plan:
            asignatura = asignaturas_dict.get(detalle.asignatura.id)
            for docente in docentes:
                if (docente.asignaturas.exists() and 
                    docente.asignaturas.filter(id=asignatura.id).exists()):
                    for bloque in bloques_horarios.filter(jornada=jornada_grado):
                        if bloque_valido_para_docente(docente, jornada_grado, bloque):
                            key = (docente.id, grado.id, asignatura.id, bloque.id)
                            periodos_pedagogicos[key] = model.NewBoolVar(f"asignacion_{key}")

    # RESTRICCIONES PRINCIPALES
    # Variables para control de carga docente
    cargas_docentes = {}
    for docente in docentes:
        total_pedagogico = sum(periodos_pedagogicos[key] for key in periodos_pedagogicos if key[0] == docente.id)
        cargas_docentes[docente.id] = total_pedagogico

    # Verificar que cada grado no supere el nro de bloques horarios
    for grado in grados:
        total_periodos = sum(d.nro_periodos for d in detalles_por_grado.get(grado.id, []))
        total_bloques = bloques_horarios.filter(jornada=grado.jornada).count()
        if total_periodos > total_bloques:
            logs.append(f"Advertencia: Grado {grado.curso.nombre} - {grado.paralelo} requiere {total_periodos} periodos pero solo hay {total_bloques} bloques horarios disponibles")
    
    # Cada clase se imparte el número de veces del plan de estudio (con flexibilidad)
    penalizaciones_periodos_faltantes = []
    for grado in grados:
        detalles = detalles_por_grado.get(grado.id, [])
        for detalle in detalles:
            asignatura = detalle.asignatura
            expr = []
            for docente in docentes:
                for bloque in bloques_horarios.filter(jornada=grado.jornada):
                    key = (docente.id, grado.id, asignatura.id, bloque.id)
                    if key in periodos_pedagogicos:
                        expr.append(periodos_pedagogicos[key])
            
            if expr:
                # Permitir flexibilidad en el número de periodos (hasta 2 periodos menos con penalización)
                periodos_asignados = model.NewIntVar(0, detalle.nro_periodos, f"periodos_asignados_{grado.id}_{asignatura.id}")
                model.Add(periodos_asignados == sum(expr))
                
                # Penalizar si no se asignan todos los periodos requeridos
                periodos_faltantes = model.NewIntVar(0, detalle.nro_periodos, f"periodos_faltantes_{grado.id}_{asignatura.id}")
                model.Add(periodos_faltantes == detalle.nro_periodos - periodos_asignados)
                penalizaciones_periodos_faltantes.append(periodos_faltantes)
            else:
                logs.append(f"Error crítico: Sin opciones de asignación, {detalle.asignatura.nombre} en grado {grado.curso.nombre} - {grado.paralelo}")

    # Ningún docente puede dar 2 clases al mismo tiempo (restricción fuerte)
    for docente in docentes:
        for bloque in bloques_horarios:
            expr = []
            for grado in grados:
                detalles = detalles_por_grado.get(grado.id, [])
                for detalle in detalles:
                    key = (docente.id, grado.id, detalle.asignatura.id, bloque.id)
                    if key in periodos_pedagogicos:
                        expr.append(periodos_pedagogicos[key])
            model.Add(sum(expr) <= 1)
    
    # Restricción: un solo docente por asignatura en cada grado
    for grado in grados:
        detalles = detalles_por_grado.get(grado.id, [])
        for detalle in detalles:
            asignatura = detalle.asignatura
            expr_por_docente = []
            
            # Crear una variable booleana auxiliar por docente
            docente_asignado_vars = {}
            for docente in docentes:
                expr = []
                for bloque in bloques_horarios.filter(jornada=grado.jornada):
                    key = (docente.id, grado.id, asignatura.id, bloque.id)
                    if key in periodos_pedagogicos:
                        expr.append(periodos_pedagogicos[key])
                if expr:
                    docente_asignado = model.NewBoolVar(f"docente_asignado_{docente.id}_{grado.id}_{asignatura.id}")
                    # docente_asignado = 1 si este docente da al menos un bloque de esa asignatura en ese grado
                    model.Add(sum(expr) > 0).OnlyEnforceIf(docente_asignado)
                    model.Add(sum(expr) == 0).OnlyEnforceIf(docente_asignado.Not())
                    docente_asignado_vars[docente.id] = docente_asignado
                    expr_por_docente.append(docente_asignado)
            
            if expr_por_docente:
                # Como máximo un docente puede dar la asignatura en ese grado
                model.Add(sum(expr_por_docente) <= 1)


    # Cada bloque en cada grado debe tener como máximo una asignatura
    for (g_id, b_id), var in bloques_usados.items():
        expr = []
        for detalle in detalles_por_grado.get(g_id, []):
            for docente in docentes:
                key = (docente.id, g_id, detalle.asignatura.id, b_id)
                if key in periodos_pedagogicos:
                    expr.append(periodos_pedagogicos[key])
        if expr:
            model.Add(sum(expr) <= 1)
            model.Add(sum(expr) >= 1).OnlyEnforceIf(var)
            model.Add(sum(expr) == 0).OnlyEnforceIf(var.Not())

    # Límites de la carga horaria docente (con flexibilidad y penalizaciones)
    MAX_PERIODOS_DOCENTES = 25  # Aumentado de 25 a 30 con penalización por sobrecarga
    MAX_PERIODOS_DIRECTIVOS = 10  # Aumentado de 6 a 10 con penalización
    
    # Variables para penalización de sobrecarga
    penalizaciones_sobrecarga = []
    
    for docente in docentes:
        expr = []
        for key in periodos_pedagogicos:
            if key[0] == docente.id:
                expr.append(periodos_pedagogicos[key])
        
        if expr:
            funciones = [f.nombre.upper() for f in docente.funciones.all()]
            if "DIRECTIVO" in funciones:
                max_permitido = MAX_PERIODOS_DIRECTIVOS
            else:
                max_permitido = MAX_PERIODOS_DOCENTES
            
            # Crear variable de sobrecarga
            sobrecarga = model.NewIntVar(0, 2, f"sobrecarga_{docente.id}")
            model.Add(sobrecarga >= sum(expr) - max_permitido)
            model.Add(sobrecarga >= 0)
            penalizaciones_sobrecarga.append(sobrecarga)
            
            # Restricción flexible: permitir hasta 5 periodos extra con penalización
            model.Add(sum(expr) <= max_permitido + 2)

    # Penalización por bloques sin usar (huecos)
    penalizaciones_huecos = []
    for (g_id, b_id), var in bloques_usados.items():
        penalizaciones_huecos.append(var.Not())
    
    # FUNCIÓN OBJETIVO con penalizaciones
    objetivo = model.NewIntVar(-100000, 1000000, "objetivo")
    
    # Peso para cada componente de la función objetivo
    PESO_ASIGNACION = 1000  # Recompensa por asignar periodos
    PESO_SOBRECARGA = -100  # Penalización por sobrecarga
    PESO_PERIODOS_FALTANTES = -200  # Penalización fuerte por periodos faltantes
    PESO_HUECOS = -50  # Penalización por huecos
    
    model.Add(
        objetivo == 
        PESO_ASIGNACION * sum(cargas_docentes.values()) +
        PESO_SOBRECARGA * sum(penalizaciones_sobrecarga) +
        PESO_PERIODOS_FALTANTES * sum(penalizaciones_periodos_faltantes) +
        PESO_HUECOS * sum(penalizaciones_huecos)
    )
    
    model.Maximize(objetivo)

    # Resolver modelo con estrategias para encontrar solución factible
    solver = cp_model.CpSolver()
    solver.parameters.log_search_progress = True
    solver.parameters.num_search_workers = 8
    solver.parameters.max_time_in_seconds = 300
    
    # Si no encuentra solución en tiempo normal, intentar con más tiempo
    solver_status = solver.Solve(model)
    
    if solver_status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        logs.append("Primer intento fallido, intentando con más tiempo...")
        solver.parameters.max_time_in_seconds = 600
        solver_status = solver.Solve(model)
    
    # output
    if solver_status == cp_model.MODEL_INVALID:
        tiempo_resolucion = f"{solver.WallTime():.2f} segundos"
        logs.append("Posible causa: Hay un problema con la configuración de los datos")
        logs.append("Revisión necesaria: Verifique que todos los grados tengan planes de estudio y que los docentes estén correctamente asignados a las asignaturas")
        return Response({
            "status": "MODEL_INVALID",
            "logs": logs,
            "success": False,
            "resultado": "Modelo inválido",
            "tiempo_resolucion": tiempo_resolucion}, status=status.HTTP_200_OK)
    elif solver_status == cp_model.INFEASIBLE:
        tiempo_resolucion = f"{solver.WallTime():.2f} segundos"
        logs.append("Posible causa: No hay suficiente disponibilidad para asignar todas las clases con las restricciones actuales")
        logs.append("Sugerencias:")
        logs.append("- Aumente los bloques horarios disponibles")
        logs.append("- Verifique que haya suficientes docentes calificados para todas las asignaturas")
        logs.append("- Revise que los docentes tengan disponibilidad en las jornadas requeridas")
        return Response({"status": "INFEASIBLE", 
                        "logs": logs, 
                        "success": False,
                        "resultado": "No se pudo generar un horario válido (modelo infactible)",
                        "tiempo_resolucion": tiempo_resolucion}, status=status.HTTP_200_OK)
    
    if solver_status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        periodos_por_docente = {docente.id: 0 for docente in docentes}
        periodos_docentes_por_grado = {(d.id, g.id): 0 for d in docentes for g in grados}
        periodos_asignaturas_por_grado = {(d.id, g.id, a.id): 0 for d in docentes for g in grados for a in asignaturas_dict.values()}
        horarios_por_grado = {}
        
        for key, var in periodos_pedagogicos.items():
            if solver.Value(var):
                docente_id, grado_id, asignatura_id, bloque_id = key
                docente = docentes_dict[docente_id]
                grado = grados_dict[grado_id]
                asignatura = asignaturas_dict[asignatura_id]
                
                if grado_id not in horarios_por_grado:
                    horarios_por_grado[grado_id] = {
                        "detalle_grado": academico_serializers.GradoExtraSimpleSerializer(grado).data,
                        "horarios": []
                    }
                
                horarios_por_grado[grado_id]["horarios"].append({
                    "docente": docente_id,
                    "bloque_horario": bloque_id,
                    "asignatura": asignatura_id,
                    "dia": bloques_horarios_dict.get(bloque_id, '').dia,
                })
                
                periodos_por_docente[docente_id] += 1
                periodos_docentes_por_grado[(docente_id, grado_id)] += 1
                periodos_asignaturas_por_grado[(docente_id, grado_id, asignatura_id)] += 1
        
        # Calcular estadísticas
        total_periodos_faltantes = 0
        for grado in grados:
            detalles = detalles_por_grado.get(grado.id, [])
            for detalle in detalles:
                asignatura = detalle.asignatura
                periodos_asignados = 0
                for docente in docentes:
                    for bloque in bloques_horarios.filter(jornada=grado.jornada):
                        key = (docente.id, grado.id, asignatura.id, bloque.id)
                        if key in periodos_pedagogicos and solver.Value(periodos_pedagogicos[key]):
                            periodos_asignados += 1
                
                if periodos_asignados < detalle.nro_periodos:
                    total_periodos_faltantes += (detalle.nro_periodos - periodos_asignados)
        
        total_sobrecarga = 0
        for docente in docentes:
            funciones = [f.nombre.upper() for f in docente.funciones.all()]
            max_permitido = MAX_PERIODOS_DIRECTIVOS if "DIRECTIVO" in funciones else MAX_PERIODOS_DOCENTES
            total_periodos = periodos_por_docente[docente.id]
            if total_periodos > max_permitido:
                total_sobrecarga += (total_periodos - max_permitido)
        
        total_huecos = sum(1 - solver.Value(var) for var in bloques_usados.values())
        
        resumen_docentes = []
        for docente_id, total_periodos in periodos_por_docente.items():
            docente = docentes_dict[docente_id]
            funciones = [f.nombre.upper() for f in docente.funciones.all()]
            max_permitido = MAX_PERIODOS_DIRECTIVOS if "DIRECTIVO" in funciones else MAX_PERIODOS_DOCENTES
            sobrecarga = max(0, total_periodos - max_permitido)
            
            resumen_docentes.append({
                "docente_id": docente.id,
                "docente_nombre": f"{docente.primer_nombre} {docente.apellido_paterno}",
                "total_periodos": total_periodos,
                "max_permitido": max_permitido,
                "sobrecarga": sobrecarga,
                "es_directivo": "DIRECTIVO" in funciones
            })
        
        resumen_docentes_grado = {}
        for (docente_id, grado_id), var in periodos_docentes_por_grado.items():
            if var == 0:
                continue
            docente = docentes_dict[docente_id]
            grado = grados_dict[grado_id]
            
            if docente_id not in resumen_docentes_grado:
                resumen_docentes_grado[docente_id] = {
                    "docente": academico_serializers.DocenteExtraSimpleSerializer(docente).data,
                    "grados": {}
                }
            
            resumen_docentes_grado[docente_id]["grados"][grado_id] = {
                "detalle_grado": academico_serializers.GradoExtraSimpleSerializer(grado).data,
                "total_periodos": var,
                "asignaturas": []
            }
            
            asignaturas = [
                a for a in asignaturas_dict.values()
                if periodos_asignaturas_por_grado.get((docente_id, grado_id, a.id), 0) > 0
            ]
            
            for a in asignaturas:
                resumen_docentes_grado[docente_id]["grados"][grado_id]["asignaturas"].append({
                    "asignatura": academico_serializers.AsignaturaExtraSimpleSerializer(a).data,
                    "total_periodos": periodos_asignaturas_por_grado[(docente_id, grado_id, a.id)]
                })
        
        tiempo_resolucion = f"{solver.WallTime():.2f} segundos"
        valor_objetivo = solver.Value(objetivo)
        
        return Response({
            "resumen_docentes": resumen_docentes,
            "horarios_por_grado": horarios_por_grado,
            "periodos_docentes_por_grado": resumen_docentes_grado,
            "status": "OK",
            "success": True,
            "logs": logs,
            "tiempo_resolucion": tiempo_resolucion,
            "resultado": "Horarios generados exitosamente",
            "estadisticas": {
                "valor_objetivo": valor_objetivo,
                "periodos_faltantes": total_periodos_faltantes,
                "sobrecarga_total": total_sobrecarga,
                "huecos_total": total_huecos,
                "calidad_solucion": "ÓPTIMA" if solver_status == cp_model.OPTIMAL else "FACTIBLE"
            }
        }, status=status.HTTP_200_OK)
    else:
        logs.append("Posible causa: El sistema no encontró una solución óptima en el tiempo asignado")
        logs.append("Sugerencias:")
        logs.append("- Aumente el tiempo de búsqueda para la generación de horarios")
        logs.append("- Revise si hay restricciones demasiado estrictas")
        logs.append("- Verifique que los datos de entrada sean consistentes")
        return Response({"status": "NO_SOLUTION", "success": False, "logs": logs}, status=status.HTTP_400_BAD_REQUEST)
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
                                nro_periodos=total_periodos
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
    

from rest_framework import viewsets

class BloqueHorarioViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = models.BloqueHorario.objects.all()
    serializer_class = serializers.BloqueHorarioSerializer

class BloquesHorariosView(APIView):
    def get(self, request, format=None):
        bloques_horarios = models.BloqueHorario.objects.filter(activo=True).order_by('dia').order_by('hora_inicio')
        if not bloques_horarios.exists():
            return Response({"error": "No hay bloques horarios activos", "success": False}, 
                            status=status.HTTP_400_BAD_REQUEST)
        serializer = serializers.BloqueHorarioSerializer(instance=bloques_horarios, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
        

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def get_bloques_horarios_by_grado(request):
    grado_id = request.data.get('grado_id')
    if not grado_id:
        return Response({"error": "El ID del grado es requerido", "success": False}, 
                        status=status.HTTP_400_BAD_REQUEST)
    try:
        grado = academico_models.Grado.objects.get(id=grado_id, activo=True)
    except academico_models.Grado.DoesNotExist:
        return Response({"error": "El grado no existe o no está activo", "success": False}, 
                        status=status.HTTP_404_NOT_FOUND)
    bloques_horarios = models.BloqueHorario.objects.filter(jornada=grado.jornada).order_by('dia').order_by('hora_inicio')
    if not bloques_horarios.exists():
        return Response({"error": "No hay bloques horarios activos para la jornada de este grado", "success": False}, 
                        status=status.HTTP_400_BAD_REQUEST)
    serializer = serializers.BloqueHorarioSerializer(instance=bloques_horarios, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)