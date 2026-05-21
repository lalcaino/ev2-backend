from django.db import models

from django.contrib.auth.models import AbstractUser

# Cambiamos la herencia a AbstractUser
class Usuario(AbstractUser):
    # AbstractUser ya incluye: username, password, first_name, last_name, email, is_staff, is_active, date_joined.
    # Así que solo necesitamos forzar que el email sea único y obligatorio.
    email = models.EmailField(unique=True, help_text='Correo para login')
    
    # Puedes agregar campos extra tuyos aquí, por ejemplo:
    telefono = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"