# inventario/views.py - COMPLETO
from django.shortcuts import render

from inventario.models import Producto





def inicio(request):
    # Traemos los 3 productos más recientes ordenados de más nuevo a más viejo (-)
    ultimos_productos = Producto.objects.all().order_by('-fecha_creacion')[:3]
    
    # Enviamos esos productos al template
    contexto = {
        'ultimos_productos': ultimos_productos
    }
    return render(request, 'inicio.html', contexto)






