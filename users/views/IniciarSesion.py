# inventario/views.py - COMPLETO

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from users.models import *
from django.contrib.auth import authenticate



@api_view(['POST'])
def iniciar_sesion(request):
    # Ahora React nos enviará el 'email' en lugar del 'username'
    email = request.data.get('email')
    password = request.data.get('password')

    try:
        # 1. Buscamos en la base de datos qué usuario tiene este correo
        usuario_db = Usuario.objects.get(email=email)
        
        # 2. Le pasamos a Django el username de ese usuario junto con la contraseña
        user = authenticate(request, username=usuario_db.username, password=password)
        
    except Usuario.DoesNotExist:
        # Si el correo no existe en la base de datos, lo dejamos como None
        user = None

    # 3. Verificamos si la autenticación fue exitosa
    if user is not None:
        return Response({
            'mensaje': 'Login exitoso',
            'usuario': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'is_superuser': user.is_superuser
            }
        })
    else:
        return Response({'error': 'Correo o contraseña incorrectos'}, status=status.HTTP_400_BAD_REQUEST)