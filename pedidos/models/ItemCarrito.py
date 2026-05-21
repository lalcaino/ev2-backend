from django.db import models
from .Carrito import Carrito
from inventario.models import *


class ItemCarrito(models.Model):
    carrito = models.ForeignKey(Carrito, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    @property
    def subtotal(self):
        # Calcula precio x cantidad automáticamente
        return self.producto.precio_clp * self.cantidad

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre}"