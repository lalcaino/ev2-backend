# inventario/views.py - COMPLETO
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from inventario.models import Producto, Categoria

# ========== VISTAS PARA CATEGORÍAS ==========
@login_required(login_url='/admin/login/')
def listar_categorias(request):
    """Listar categorías con búsqueda"""
    query = request.GET.get('q', '')
    
    if query:
        categorias = Categoria.objects.filter(nombre__icontains=query)
    else:
        categorias = Categoria.objects.all()
    
    # Contar productos por categoría
    for categoria in categorias:
        categoria.product_count = Producto.objects.filter(categoria=categoria).count()
    
    # Ordenar por nombre
    categorias = categorias.order_by('nombre')
    
    context = {
        'categorias': categorias,
        'query': query,
        'total_categorias': categorias.count(),
    }
    
    return render(request, 'categorias/listar.html', context)