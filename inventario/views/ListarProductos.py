# inventario/views.py - COMPLETO
from django.shortcuts import render
from django.db.models import Q
from inventario.models import *

#@login_required(login_url='/admin/login/')
def listar_productos(request):
    """
    Lista productos con búsqueda avanzada y filtro por categoría
    """
    # Obtener parámetros de búsqueda
    query = request.GET.get('q', '')  # Búsqueda por texto
    categoria_id = request.GET.get('categoria', '')  # Filtro por categoría
    
    # Obtener todas las categorías para el filtro
    categorias = Categoria.objects.all().order_by('nombre')
    
    # Iniciar con todos los productos
    productos = Producto.objects.select_related('categoria').all()
    
    # Aplicar filtro de búsqueda por texto (nombre o descripción)
    if query:
        productos = productos.filter(
            Q(nombre__icontains=query) | 
            Q(descripcion__icontains=query)
        )
    
    # Aplicar filtro por categoría
    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    
    # Ordenar por nombre
    productos = productos.order_by('nombre')
    
    # Si hay búsqueda, obtener categoría seleccionada
    categoria_seleccionada = None
    if categoria_id:
        try:
            categoria_seleccionada = Categoria.objects.get(id=categoria_id)
        except Categoria.DoesNotExist:
            pass
    
    # Calcular estadísticas
    total_productos = productos.count()
    
    # Calcular precio promedio
    precio_promedio = 0
    if total_productos > 0:
        suma_precios = sum([p.precio_clp for p in productos])
        precio_promedio = suma_precios / total_productos
    
    context = {
        'productos': productos,
        'categorias': categorias,
        'query': query,
        'categoria_id': categoria_id,
        'categoria_seleccionada': categoria_seleccionada,
        'total_productos': total_productos,
        'precio_promedio': precio_promedio,
    }
    
    return render(request, 'productos/listar.html', context)