from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import serializers
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.decorators import authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

@api_view(['POST'])
def login(request):
    user = get_object_or_404(User, username=request.data['username'])
    if not user.check_password(request.data['password']):
        return Response({'error':'Credenciales incorrectas'}, status=status.HTTP_400_BAD_REQUEST)
    Token.objects.filter(user=user).delete()
    token, created = Token.objects.get_or_create(user=user)
    serializer = serializers.UserSerializer(instance=user)
    return Response({'token':token.key, 
                        'user':serializer.data}, 
                        status=status.HTTP_200_OK)