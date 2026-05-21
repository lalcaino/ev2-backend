from django.db import models
from .Categoria import Categoria


class Producto(models.Model):
    # PROTECT evita que borres una categoría si aún tiene productos asociados
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    nombre = models.CharField(max_length=200)
    descripcion = models.CharField(null=True,max_length=800)
    slug = models.SlugField(unique=True)
    precio_clp = models.IntegerField(help_text='Precio sin decimales')
    stock = models.IntegerField(default=0)
    especificaciones = models.JSONField(blank=True, null=True, help_text='Campo flexible para DPI, switches, etc.')
    destacado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre