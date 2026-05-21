from django.db import models
from .Orden import Orden

class PagoTransbank(models.Model):
    orden = models.OneToOneField(Orden, on_delete=models.CASCADE, related_name='pago')
    token_ws = models.CharField(max_length=255, unique=True, help_text='Token devuelto por Webpay')
    authorization_code = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=50, help_text='AUTHORIZED, REJECTED')
    fecha_transaccion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago Orden #{self.orden.id} - {self.status}"