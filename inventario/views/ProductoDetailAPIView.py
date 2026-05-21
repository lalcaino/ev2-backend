
from inventario.models import Producto
from rest_framework import generics
from inventario.serializers import ProductoSerializer


class ProductoDetailAPIView(generics.RetrieveAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer