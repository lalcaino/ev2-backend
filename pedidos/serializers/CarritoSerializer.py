from rest_framework import serializers
from pedidos.models import Carrito
from .ItemCarritoSerializer import ItemCarritoSerializer



class CarritoSerializer(serializers.ModelSerializer):
    # Anidamos los items para que al pedir el carrito, lleguen todos sus productos
    items = ItemCarritoSerializer(many=True, read_only=True)
    total_carrito = serializers.ReadOnlyField() # Llama a tu @property

    class Meta:
        model = Carrito
        fields = ['id', 'items', 'total_carrito', 'fecha_actualizacion']