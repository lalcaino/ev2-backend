from inventario.models import ImagenProducto
from rest_framework import serializers

# serializers.py
class ImagenProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenProducto
        # Añadimos 'producto' a los fields para poder enlazarlo al crear
        fields = ['id', 'producto', 'imagen', 'es_principal', 'orden']