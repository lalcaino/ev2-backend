from django.db import models
from .Orden import Orden
from inventario.models import *


class ItemOrden(models.Model):
    orden = models.ForeignKey(Orden, on_delete=models.CASCADE, related_name='items')
    # PROTECT: ¡Nunca debes poder borrar un producto si ya fue comprado y está en una orden!
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.IntegerField(help_text='Congela el precio al momento de la compra')

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre} (Orden #{self.orden.id})"