# inventario/views.py - COMPLETO
from django.shortcuts import get_object_or_404
from pedidos.models import Carrito, ItemCarrito
from inventario.models import Producto 
from pedidos.serializers import CarritoSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.shortcuts import get_object_or_404


# 2. Vista para AGREGAR al carrito
class AgregarAlCarritoView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # 1. Obtenemos el carrito del usuario
        carrito, created = Carrito.objects.get_or_create(usuario=request.user)
        
        # 2. Recibimos los datos que nos mande React
        producto_id = request.data.get('producto_id')
        cantidad = int(request.data.get('cantidad', 1))

        # 3. Verificamos que el producto exista en la base de datos
        producto = get_object_or_404(Producto, id=producto_id)

        # 4. Buscamos si el producto YA ESTÁ en el carrito
        item, item_created = ItemCarrito.objects.get_or_create(
            carrito=carrito,
            producto=producto,
            defaults={'cantidad': cantidad} # Si no existe, lo crea con esta cantidad
        )

        # 5. Si ya existía, le sumamos la nueva cantidad
        if not item_created:
            item.cantidad += cantidad
            item.save()

        # Devolvemos el carrito actualizado para que React refresque la pantalla
        serializer = CarritoSerializer(carrito)
        return Response(serializer.data, status=status.HTTP_200_OK)