# inventario/views.py - COMPLETO
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from inventario.models import Producto, Categoria
from django.shortcuts import get_object_or_404



@login_required(login_url='/admin/login/')
def eliminar_categoria(request, id):
    """Eliminar una categoría"""
    categoria = get_object_or_404(Categoria, id=id)
    
    if request.method == 'POST':
        # Verificar si hay productos asociados
        productos_asociados = Producto.objects.filter(categoria=categoria).count()
        
        if productos_asociados > 0:
            messages.warning(request, f'⚠️ No se puede eliminar la categoría "{categoria.nombre}" porque tiene {productos_asociados} productos asociados.')
            return redirect('listar_categorias')
        
        nombre_categoria = categoria.nombre
        categoria.delete()
        messages.success(request, f'🗑️ Categoría "{nombre_categoria}" eliminada exitosamente.')
        return redirect('listar_categorias')
    
    return render(request, 'categorias/confirmar_eliminar.html', {
        'categoria': categoria
    })