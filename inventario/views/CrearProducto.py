# inventario/views.py - COMPLETO
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from inventario.forms import *




@login_required(login_url='/admin/login/')
def crear_producto(request):
    """Crear un nuevo producto"""
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" creado exitosamente.')
            return redirect('listar_productos')
        else:
            messages.error(request, '❌ Error al crear el producto. Revise los datos.')
    else:
        form = ProductoForm()
    
    return render(request, 'productos/form_producto.html', {
        'form': form,
        'titulo': 'Crear Nuevo Producto'
    })