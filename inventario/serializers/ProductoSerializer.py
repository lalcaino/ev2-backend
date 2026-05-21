from rest_framework import serializers
from .ImagenProductoSerializer import ImagenProductoSerializer
from inventario.models import Producto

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