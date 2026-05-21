# inventario/views.py - COMPLETO
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from users.models import *

@api_view(['POST'])
def registrar_usuario(request):
    data = request.data
    
    try:
        # 1. Verificar si el usuario o el email ya existen para no duplicar
        if Usuario.objects.filter(username=data['username']).exists():
            return Response({'error': 'Este nombre de usuario ya está en uso.'}, status=status.HTTP_400_BAD_REQUEST)
            
        if Usuario.objects.filter(email=data['email']).exists():
            return Response({'error': 'Este correo electrónico ya está registrado.'}, status=status.HTTP_400_BAD_REQUEST)

        # 2. Crear el nuevo usuario
        nuevo_usuario = Usuario(
            username=data['username'],
            email=data['email'],
            first_name=data['nombre'],
            last_name=data['apellidos']
        )
        
        # 3. ¡MUY IMPORTANTE! Encriptar la contraseña antes de guardar
        nuevo_usuario.set_password(data['password']) 
        nuevo_usuario.save()

        return Response({'mensaje': 'Cuenta creada con éxito'}, status=status.HTTP_201_CREATED)

    except Exception as e:
        print("Error en registro:", str(e))
        return Response({'error': 'Hubo un problema al crear la cuenta.'}, status=status.HTTP_400_BAD_REQUEST)