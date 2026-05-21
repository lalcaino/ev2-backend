from rest_framework import generics
from pedidos.models import Orden
from pedidos.serializers.OrdenSerializer import OrdenSerializer

class OrdenesUsuarioListView(generics.ListAPIView):
    serializer_class = OrdenSerializer

    def get_queryset(self):
        # Obtenemos el ID del usuario desde la URL
        usuario_id = self.kwargs['usuario_id']
        
        # Filtramos las órdenes por usuario y las ordenamos de la más nueva a la más antigua
        # PRO TIP: Usamos prefetch_related para evitar el problema de "N+1 queries" y hacer la base de datos muy rápida.
        return Orden.objects.filter(usuario_id=usuario_id)\
                            .prefetch_related('items__producto')\
                            .order_by('-fecha_creacion')