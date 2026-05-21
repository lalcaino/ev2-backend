from django.db import models
from inventario.models import *
from .Usuario import Usuario

class Resena(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='resenas')
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='resenas')
    calificacion = models.PositiveSmallIntegerField(help_text='Estrellas de 1 a 5')
    comentario = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reseña de {self.usuario.nombre} para {self.producto.nombre}"