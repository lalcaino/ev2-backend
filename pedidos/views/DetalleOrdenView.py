# views.py (en Django)
from rest_framework import generics
from pedidos.models import Orden # Asegúrate de importar tu modelo
from pedidos.serializers.OrdenSerializer import OrdenSerializer # Y tu serializador

# Agrega esta vista:
class DetalleOrdenView(generics.RetrieveAPIView):
    queryset = Orden.objects.all()
    serializer_class = OrdenSerializer