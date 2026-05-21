# ============================================================
# dashboard_views.py
# Ubicación: pedidos/dashboard_views.py
# ============================================================
from django.contrib.auth import get_user_model
from django.db.models import Sum, Count, Avg
from django.db.models.functions import TruncMonth, TruncDate
from django.utils.text import slugify
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from rest_framework import generics, serializers as drf_serializers
from datetime import datetime, timedelta

from pedidos.models import Orden, ItemOrden
from inventario.models import Categoria, Producto
from rest_framework.parsers import MultiPartParser, FormParser
from inventario.models import ImagenProducto # Asegúrate de importar el modelo

Usuario = get_user_model()


# ============================================================
# 1. ESTADÍSTICAS  →  GET /api/dashboard/stats/
# ============================================================
class DashboardStatsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        hoy          = datetime.now()
        hace_7_dias  = hoy - timedelta(days=7)
        hace_6_meses = hoy - timedelta(days=180)
        inicio_mes   = hoy.replace(day=1, hour=0, minute=0, second=0)

        ingresos_qs = (
            Orden.objects
            .filter(estado='PAGADA', fecha_creacion__gte=hace_6_meses)
            .annotate(mes=TruncMonth('fecha_creacion'))
            .values('mes')
            .annotate(total=Sum('total_clp'))
            .order_by('mes')
        )

        pedidos_dia_qs = (
            Orden.objects
            .filter(fecha_creacion__gte=hace_7_dias)
            .annotate(dia=TruncDate('fecha_creacion'))
            .values('dia')
            .annotate(cantidad=Count('id'))
            .order_by('dia')
        )

        top_productos_qs = (
            ItemOrden.objects
            .filter(orden__estado='PAGADA')
            .values('producto__id', 'producto__nombre')
            .annotate(cantidad=Sum('cantidad'))
            .order_by('-cantidad')[:5]
        )

        ventas_cat_qs = (
            ItemOrden.objects
            .filter(orden__estado='PAGADA', orden__fecha_creacion__gte=inicio_mes)
            .values('producto__categoria__nombre')
            .annotate(total=Sum('cantidad'))
            .order_by('-total')
        )

        ticket = Orden.objects.filter(estado='PAGADA').aggregate(avg=Avg('total_clp'))

        def ingresos_por_anio(anio):
            qs = (
                Orden.objects
                .filter(estado='PAGADA', fecha_creacion__year=anio)
                .annotate(mes=TruncMonth('fecha_creacion'))
                .values('mes')
                .annotate(total=Sum('total_clp'))
                .order_by('mes')
            )
            resultado = [0] * 12
            for item in qs:
                resultado[item['mes'].month - 1] = item['total']
            return resultado

        ventas_mes      = Orden.objects.filter(estado='PAGADA', fecha_creacion__gte=inicio_mes).aggregate(t=Sum('total_clp'))['t'] or 0
        total_pedidos   = Orden.objects.count()
        pedidos_mes     = Orden.objects.filter(fecha_creacion__gte=inicio_mes).count()
        total_productos = Producto.objects.count()
        sin_stock       = Producto.objects.filter(stock=0).count()
        stock_bajo      = Producto.objects.filter(stock__gt=0, stock__lte=3).count()

        return Response({
            'resumen': {
                'ventas_mes':      ventas_mes,
                'total_pedidos':   total_pedidos,
                'pedidos_mes':     pedidos_mes,
                'total_productos': total_productos,
                'sin_stock':       sin_stock,
                'stock_bajo':      stock_bajo,
            },
            'ingresos_mensuales': [
                {'mes': i['mes'].strftime('%b'), 'total': i['total']}
                for i in ingresos_qs
            ],
            'pedidos_por_dia': [
                {'dia': p['dia'].strftime('%a'), 'cantidad': p['cantidad']}
                for p in pedidos_dia_qs
            ],
            'top_productos': [
                {'nombre': t['producto__nombre'], 'cantidad': t['cantidad']}
                for t in top_productos_qs
            ],
            'ventas_por_categoria': [
                {'categoria': v['producto__categoria__nombre'] or 'Sin categoría', 'total': v['total']}
                for v in ventas_cat_qs
            ],
            'ticket_promedio': round(ticket['avg'] or 0),
            'comparativo': {
                str(hoy.year):     ingresos_por_anio(hoy.year),
                str(hoy.year - 1): ingresos_por_anio(hoy.year - 1),
            }
        })


# ============================================================
# 2. TODOS LOS PEDIDOS (admin)  →  GET /api/dashboard/ordenes/
# ============================================================
class OrdenListAdminView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        ordenes = Orden.objects.prefetch_related('items__producto').order_by('-fecha_creacion')
        data = []
        for o in ordenes:
            data.append({
                'id':             o.id,
                'nombres':        o.nombres or '',
                'email':          o.email or '',
                'telefono':       o.telefono or '',
                'direccion':      o.direccion or '',
                'comuna':         o.comuna or '',
                'region':         o.region or '',
                'total_clp':      o.total_clp,
                'estado':         o.estado,
                'medio_pago':     o.medio_pago or '',
                'fecha_creacion': o.fecha_creacion,
                'items': [
                    {
                        'producto': {
                            'id':     item.producto.id,
                            'nombre': item.producto.nombre,
                        },
                        'cantidad':        item.cantidad,
                        'precio_unitario': item.precio_unitario,
                    }
                    for item in o.items.all()
                ]
            })
        return Response(data)


# ============================================================
# 3. USUARIOS  →  GET /api/dashboard/usuarios/
# ============================================================
class UsuarioListAdminView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        usuarios = Usuario.objects.all().order_by('-date_joined')
        data = []
        for u in usuarios:
            ordenes_qs    = Orden.objects.filter(email=u.email)
            total_gastado = ordenes_qs.filter(estado='PAGADA').aggregate(t=Sum('total_clp'))['t'] or 0
            data.append({
                'id':             u.id,
                'username':       u.username,
                'email':          u.email,
                'is_superuser':   u.is_superuser,
                'total_pedidos':  ordenes_qs.count(),
                'total_gastado':  total_gastado,
                'fecha_registro': u.date_joined,
            })
        return Response(data)


# ============================================================
# 4. CRUD CATEGORÍAS  →  /api/dashboard/categorias/
# ============================================================
class CategoriaSerializer(drf_serializers.ModelSerializer):
    productos_count = drf_serializers.SerializerMethodField()

    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'slug', 'productos_count']

    def get_productos_count(self, obj):
        return obj.productos.count()

class CategoriaListCreateView(generics.ListCreateAPIView):
    queryset = Categoria.objects.all().order_by('nombre')
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminUser]

class CategoriaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAdminUser]


# ============================================================
# 5. CRUD PRODUCTOS  →  /api/dashboard/productos/
# ============================================================
class ProductoAdminSerializer(drf_serializers.ModelSerializer):
    # Devuelve el nombre de la categoría para mostrar en la tabla
    categoria_nombre = drf_serializers.CharField(source='categoria.nombre', read_only=True)
    imagen_principal = drf_serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            'id', 'nombre', 'slug', 'precio_clp', 'stock',
            'descripcion', 'destacado',
            'categoria',          # ID — para escribir (POST/PATCH)
            'categoria_nombre',   # nombre — para leer (GET)
            'imagen_principal',
        ]
        extra_kwargs = {
            # El slug se auto-genera si no viene en el payload
            'slug': {'required': False, 'allow_blank': True},
        }

    def get_imagen_principal(self, obj):
        imagen = obj.imagenes.filter(es_principal=True).first() or obj.imagenes.first()
        if imagen and imagen.imagen:
            # self.context.get('request') obtiene el dominio actual automáticamente
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(imagen.imagen.url)
            return f"http://127.0.0.1:8000{imagen.imagen.url}" # Fallback
        return None


class ProductoListCreateView(generics.ListCreateAPIView):
    queryset = Producto.objects.select_related('categoria').order_by('-fecha_creacion')
    serializer_class = ProductoAdminSerializer

    def get_permissions(self):
        return [] if self.request.method == 'GET' else [IsAdminUser()]

    def perform_create(self, serializer):
        instance = serializer.save()
        # Auto-generar slug si vino vacío o no vino
        if not instance.slug:
            instance.slug = slugify(instance.nombre)
            instance.save()


class ProductoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.select_related('categoria').all()
    serializer_class = ProductoAdminSerializer

    def get_permissions(self):
        return [] if self.request.method == 'GET' else [IsAdminUser()]

    def perform_update(self, serializer):
        instance = serializer.save()
        # Si el slug quedó vacío después de editar, regenerarlo
        if not instance.slug:
            instance.slug = slugify(instance.nombre)
            instance.save()

# ============================================================
# 6. CRUD IMÁGENES DE PRODUCTOS 
# ============================================================
class ImagenProductoDashboardSerializer(drf_serializers.ModelSerializer):
    class Meta:
        model = ImagenProducto
        fields = ['id', 'producto', 'imagen', 'es_principal', 'orden']

class ImagenProductoListCreateView(generics.ListCreateAPIView):
    queryset = ImagenProducto.objects.all().order_by('orden')
    serializer_class = ImagenProductoDashboardSerializer
    permission_classes = [IsAdminUser]
    # ¡CRUCIAL! Esto permite que la vista acepte archivos (FormData)
    parser_classes = [MultiPartParser, FormParser] 

class ImagenProductoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ImagenProducto.objects.all()
    serializer_class = ImagenProductoDashboardSerializer
    permission_classes = [IsAdminUser]
    # También lo ponemos aquí por si necesitas hacer un PATCH a una imagen
    parser_classes = [MultiPartParser, FormParser]
