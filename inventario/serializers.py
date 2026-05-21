from rest_framework import serializers
from .models import Producto
from .models import Carrito, ItemCarrito, ImagenProducto


# 1. NUEVO: Creamos el serializador para la galería
class ImagenProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenProducto
        fields = ['id', 'imagen', 'es_principal', 'orden']

class ProductoSerializer(serializers.ModelSerializer):
    # Creamos un campo "mágico" para recuperar la imagen principal
    imagen_principal = serializers.SerializerMethodField()

    imagenes = ImagenProductoSerializer(many=True, read_only=True)

    categoria = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = Producto
        # Asegúrate de incluir 'imagen_principal' en los fields
        fields = ['id', 'nombre', 'slug', 'precio_clp', 'stock', 'especificaciones', 'destacado', 'imagen_principal', 'imagenes','categoria','descripcion']

    def get_imagen_principal(self, obj):
        # 1. Buscamos la imagen marcada como "es_principal=True"
        imagen = obj.imagenes.filter(es_principal=True).first()
        
        # 2. Si olvidaste marcar una como principal, agarramos la primera que haya
        if not imagen:
            imagen = obj.imagenes.first()
            
        # 3. Si encontramos una imagen, devolvemos su URL completa
        if imagen and imagen.imagen:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(imagen.imagen.url)
            return f"http://127.0.0.1:8000{imagen.imagen.url}"
            
        return None # Si no hay imágenes subidas


class ItemCarritoSerializer(serializers.ModelSerializer):
    # Traemos datos extra del producto para que React no tenga que adivinarlos
    producto_nombre = serializers.ReadOnlyField(source='producto.nombre')
    producto_precio = serializers.ReadOnlyField(source='producto.precio_clp')
    subtotal = serializers.ReadOnlyField() # Llama a tu @property automáticamente

    class Meta:
        model = ItemCarrito
        fields = ['id', 'producto', 'producto_nombre', 'producto_precio', 'cantidad', 'subtotal']

class CarritoSerializer(serializers.ModelSerializer):
    # Anidamos los items para que al pedir el carrito, lleguen todos sus productos
    items = ItemCarritoSerializer(many=True, read_only=True)
    total_carrito = serializers.ReadOnlyField() # Llama a tu @property

    class Meta:
        model = Carrito
        fields = ['id', 'items', 'total_carrito', 'fecha_actualizacion']