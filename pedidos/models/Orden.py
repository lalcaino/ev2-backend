from django.db import models
from users.models import *

# -- ÓRDENES Y PAGOS --
class Orden(models.Model):
    # En Django, los "estados" fijos se manejan con CHOICES
    ESTADOS_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('PAGADA', 'Pagada'),
        ('CANCELADA', 'Cancelada'),
    ]
    
    # Datos Originales
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT, related_name='ordenes', null=True, blank=True)
    total_clp = models.IntegerField()
    estado = models.CharField(max_length=20, choices=ESTADOS_CHOICES, default='PENDIENTE')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    # --- NUEVOS CAMPOS: Datos del Cliente ---
    nombres = models.CharField(max_length=150, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    
    # --- NUEVOS CAMPOS: Datos de Envío ---
    direccion = models.CharField(max_length=255, null=True, blank=True)
    detalle_domicilio = models.CharField(max_length=255, null=True, blank=True)
    codigo_postal = models.IntegerField(null=True, blank=True)
    region = models.CharField(max_length=100, null=True, blank=True)
    comuna = models.CharField(max_length=100, null=True, blank=True)
    
    # --- NUEVOS CAMPOS: Datos de Pago ---
    medio_pago = models.CharField(max_length=50, default='Transferencia Bancaria', null=True, blank=True)
    session_id = models.CharField(max_length=100, null=True, blank=True) # Útil si después agregas Webpay o Stripe

    def __str__(self):
        # Como el usuario puede ser nulo en invitados, es mejor usar el ID o el email directo del modelo
        email_mostrar = self.email if self.email else (self.usuario.email if self.usuario else "Invitado")
        return f"Orden #{self.id} - {email_mostrar}"