from rest_framework import generics
from inventario.serializers import ProductoSerializer
from inventario.models import Producto


class ProductoListAPIView(generics.ListAPIView):
    queryset = Producto.objects.all().order_by('-fecha_creacion')
    serializer_class = ProductoSerializer

