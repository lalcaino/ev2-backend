# inventario/views.py - COMPLETO
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from inventario.forms import ProductoForm
from inventario.models import *

from django.shortcuts import get_object_or_404


@login_required(login_url='/admin/login/')
def editar_producto(request, id):
    """Editar un producto existente"""
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" actualizado exitosamente.')
            return redirect('listar_productos')
        else:
            messages.error(request, '❌ Error al actualizar el producto. Revise los datos.')
    else:
        form = ProductoForm(instance=producto)
    
    return render(request, 'productos/form_producto.html', {
        'form': form,
        'titulo': f'Editar Producto: {producto.nombre}'
    })
