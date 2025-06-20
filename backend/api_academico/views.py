from rest_framework.response import Response
from . import serializers
from . import models
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.decorators import permission_classes
from rest_framework import viewsets

class RelacionLaboralViewSet(viewsets.ModelViewSet):
    queryset = models.RelacionLaboral.objects.all()
    serializer_class = serializers.RelacionLaboralSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return models.RelacionLaboral.objects.filter(activo=True)
    def destroy(self, request, *args, **kwargs): #SOFT-DELETE
        relacion_laboral = self.get_object()
        relacion_laboral.activo = False
        relacion_laboral.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
    @action(detail=False, methods=['POST']) #endpoint personalizado
    def exists(self, request):
        nombre = request.data.get('nombre')
        if not nombre:
            return Response({'error': 'El nombre es requerido.'}, status=status.HTTP_400_BAD_REQUEST)
        exists = models.RelacionLaboral.objects.filter(nombre=nombre, activo=True).exists()
        return Response({'exists': exists}, status=status.HTTP_200_OK)



