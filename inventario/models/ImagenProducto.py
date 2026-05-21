from django.db import models
from .Producto import Producto

class ImagenProducto(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='imagenes')
    # Cambiamos URLField por ImageField para que puedas subir fotos desde el panel Admin
    imagen = models.ImageField(upload_to='productos_galeria/') 
    es_principal = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"Imagen de {self.producto.nombre}"