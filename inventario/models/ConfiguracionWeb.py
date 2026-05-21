# -- PANEL ADMIN --
from django.db import models

class ConfiguracionWeb(models.Model):
    clave = models.CharField(max_length=100, unique=True, help_text='ej: carrusel_inicio')
    valor = models.JSONField(help_text='Guarda los IDs de los productos a mostrar')

    def __str__(self):
        return self.clave