from django.db import models
from django.conf import settings

class Carrito(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='carrito')
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    @property
    def total_carrito(self):
        # Suma el subtotal de todos los items en este carrito
        return sum(item.subtotal for item in self.items.all())

    def __str__(self):
        return f"Carrito de {self.usuario.username}"