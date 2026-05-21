from rest_framework import serializers
from pedidos.models import Orden, ItemOrden
from inventario.models import Producto # Ajusta la importación según el nombre de tu app

class ProductoResumenSerializer(serializers.ModelSerializer):
    # 1. Le decimos a Django: "Oye, voy a inventar un campo llamado 'imagen'"
    imagen = serializers.SerializerMethodField()
    
    # IMPORTANTE: React espera un campo llamado 'precio', pero tu modelo usa 'precio_clp'.
    # Usamos source='precio_clp' para renombrarlo y que React no se confunda.
    precio = serializers.IntegerField(source='precio_clp', read_only=True)

    class Meta:
        model = Producto
        # Agregamos nuestros campos personalizados a la lista
        fields = ['id', 'nombre', 'precio', 'imagen']

    # 2. Esta función calcula qué enviar en el campo 'imagen'
    def get_imagen(self, obj):
        # 'obj' es el Producto actual. 
        # Buscamos en sus imágenes relacionadas (related_name='imagenes') la que sea principal
        imagen_principal = obj.imagenes.filter(es_principal=True).first()
        
        # Si olvidaste marcar una como principal, simplemente agarramos la primera que exista
        if not imagen_principal:
            imagen_principal = obj.imagenes.first()
            
        # Si encontramos una imagen, devolvemos su URL completa
        if imagen_principal and imagen_principal.imagen:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(imagen_principal.imagen.url)
            return imagen_principal.imagen.url
            
        # Si el producto no tiene fotos, devolvemos nulo
        return None

# 2. Serializador del Item de la Orden
class ItemOrdenSerializer(serializers.ModelSerializer):
    # Aquí anidamos el producto. 'read_only=True' porque solo vamos a leer datos, no a crearlos por esta vía.
    producto = ProductoResumenSerializer(read_only=True)

    class Meta:
        model = ItemOrden
        fields = ['cantidad', 'precio_unitario', 'producto']

# 3. Serializador principal de la Orden
class OrdenSerializer(serializers.ModelSerializer):
    items = ItemOrdenSerializer(many=True, read_only=True)

    class Meta:
        model = Orden
        # Agregamos TODOS los campos uno por uno, incluyendo 'items' obligatoriamente al final
        fields = [
            'id', 'usuario', 'total_clp', 'estado', 'fecha_creacion',
            'nombres', 'email', 'telefono', 
            'direccion', 'detalle_domicilio', 'codigo_postal', 'region', 'comuna',
            'medio_pago', 'session_id','items'
        ]