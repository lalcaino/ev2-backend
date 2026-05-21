from django.contrib import admin
from pedidos.models import ItemOrden,Orden,ItemCarrito,Carrito

# Register your models here.
class ItemOrdenInline(admin.TabularInline):
    model = ItemOrden
    extra = 0  # No muestra filas vacías extra
    readonly_fields = ('precio_unitario',) # Evita que cambies el precio histórico por error

class OrdenAdmin(admin.ModelAdmin):
    # Columnas que verás en la lista de órdenes
    list_display = ('id', 'nombres', 'email', 'total_clp', 'estado', 'fecha_creacion')
    
    # Filtros laterales
    list_filter = ('estado', 'fecha_creacion', 'medio_pago')
    
    # Buscador
    search_fields = ('id', 'email', 'nombres', 'rut')
    
    inlines = [ItemOrdenInline]


admin.site.register(Orden, OrdenAdmin)
admin.site.register(ItemCarrito)
admin.site.register(Carrito)