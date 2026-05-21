from pedidos.models import Carrito
from pedidos.serializers import CarritoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# 1. Vista para VER el carrito
class MiCarritoView(APIView):
    # ¡Importante! Solo usuarios logueados pueden tener carrito según tu modelo
    permission_classes = [IsAuthenticated] 

    def get(self, request):
        # get_or_create es magia pura: si el usuario no tiene carrito, se lo crea en el acto.
        carrito, created = Carrito.objects.get_or_create(usuario=request.user)
        serializer = CarritoSerializer(carrito)
        return Response(serializer.data)
