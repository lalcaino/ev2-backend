from rest_framework import serializers
from pedidos.models import ItemCarrito

class ItemCarritoSerializer(serializers.ModelSerializer):
    # Traemos datos extra del producto para que React no tenga que adivinarlos
    producto_nombre = serializers.ReadOnlyField(source='producto.nombre')
    producto_precio = serializers.ReadOnlyField(source='producto.precio_clp')
    subtotal = serializers.ReadOnlyField() # Llama a tu @property automáticamente

    class Meta:
        model = ItemCarrito
        fields = ['id', 'producto', 'producto_nombre', 'producto_precio', 'cantidad', 'subtotal']