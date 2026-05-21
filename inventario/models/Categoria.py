from django.db import models

# -- CATÁLOGO --
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, help_text='Para la URL, ej: /teclados-mecanicos')

    def __str__(self):
        return self.nombre