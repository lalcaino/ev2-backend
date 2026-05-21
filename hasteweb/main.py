import mercadopago
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse

# Agrega credenciales (Idealmente, pon esto en settings.py y usa variables de entorno)
sdk = mercadopago.SDK("APP_USR-5926888836379494-032519-b2adc8c81905813467de0ceceac0ae22-3292647325")

# Routes Ping
@api_view(['GET'])
def ping(request):
    return HttpResponse("pong")

# Route to create preference mp
@api_view(['POST'])
def create_preference(request):
    # Aquí irá tu lógica. Cuando estés listo, se ve más o menos así:
    # preference_data = {
    #     "items": [{"title": "Producto", "quantity": 1, "unit_price": 1000}]
    # }
    # preference_response = sdk.preference().create(preference_data)
    # return Response(preference_response["response"])
    
    return Response({"message": "Ruta lista para crear preferencia"})