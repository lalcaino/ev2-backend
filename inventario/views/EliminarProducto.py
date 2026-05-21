# inventario/views.py - COMPLETO
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib import messages
from inventario.models import Producto

from django.shortcuts import get_object_or_404


@login_required(login_url='/admin/login/')
def eliminar_producto(request, id):
    """Eliminar un producto"""
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == 'POST':
        nombre_producto = producto.nombre
        producto.delete()
        messages.success(request, f'🗑️ Producto "{nombre_producto}" eliminado exitosamente.')
        return redirect('listar_productos')
    
    return render(request, 'productos/confirmar_eliminar.html', {
        'producto': producto
    })