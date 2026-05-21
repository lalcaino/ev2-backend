# inventario/views.py - COMPLETO
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from inventario.forms import CategoriaForm



@login_required(login_url='/admin/login/')
def crear_categoria(request):
    """Crear una nueva categoría"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'✅ Categoría "{categoria.nombre}" creada exitosamente.')
            return redirect('listar_categorias')
        else:
            messages.error(request, '❌ Error al crear la categoría. Revise los datos.')
    else:
        form = CategoriaForm()
    
    return render(request, 'categorias/form_categoria.html', {
        'form': form,
        'titulo': 'Crear Nueva Categoría'
    })
