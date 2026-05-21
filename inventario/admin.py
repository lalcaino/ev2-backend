from django.contrib import admin
from inventario.models import ImagenProducto, Producto, Categoria




# 1. Creamos el bloque de imágenes (TabularInline las muestra en forma de tabla horizontal)
class ImagenProductoInline(admin.TabularInline):
    model = ImagenProducto
    extra = 1 # Muestra 1 espacio en blanco por defecto para subir una imagen

# 2. Le decimos a Django cómo mostrar el Producto
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio_clp', 'stock', 'destacado'] # Columnas útiles a ver
    inlines = [ImagenProductoInline] # Aquí conectamos la galería de imágenes
    prepopulated_fields = {'slug': ('nombre',)} # Autocompleta el slug basado en el nombre

# Este truco permite ver los productos comprados dentro de la vista de la Orden




# 3. Registramos los modelos en el panel
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Categoria)




