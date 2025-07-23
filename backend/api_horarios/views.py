from rest_framework import viewsets, filters, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import ActividadComplementaria
from .serializers import ActividadComplementariaSerializer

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
