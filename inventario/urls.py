# inventario/urls.py
from django.urls import path, include
from . import views
from django.conf import settings           
from django.conf.urls.static import static  
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.routers import DefaultRouter

# Importamos tu ViewSet de imágenes
from .views import ImagenProductoViewSet 

# Importamos las vistas del dashboard (archivo en pedidos/)
from pedidos.views import (
    DashboardStatsView,
    OrdenListAdminView,
    UsuarioListAdminView,
    CategoriaListCreateView,
    CategoriaDetailView,
    ProductoListCreateView,
    ProductoDetailView,
)

# 1. INICIALIZAMOS EL ROUTER Y REGISTRAMOS LA RUTA DE IMÁGENES
router = DefaultRouter()
router.register(r'imagenes-producto', ImagenProductoViewSet, basename='imagenes-producto')


urlpatterns = [
    # URLs para Productos (Django templates — panel viejo)
    path('productos/listar', views.listar_productos, name='listar_productos'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/editar/<int:id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:id>/', views.eliminar_producto, name='eliminar_producto'),

    # API pública de productos (GET — usada por el frontend de la tienda)
    path('api/productos/', views.ProductoListAPIView.as_view(), name='api_productos_list'),
    path('api/productos/<int:pk>/', views.ProductoDetailAPIView.as_view(), name='api_producto_detail'),
    
    # URLs para Categorías (Django templates — panel viejo)
    path('categorias/', views.listar_categorias, name='listar_categorias'),
    path('categorias/crear/', views.crear_categoria, name='crear_categoria'),
    path('categorias/editar/<int:id>/', views.editar_categoria, name='editar_categoria'),
    path('categorias/eliminar/<int:id>/', views.eliminar_categoria, name='eliminar_categoria'),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ── DASHBOARD ADMIN ──────────────────────────────────────
    path('api/dashboard/stats/',               DashboardStatsView.as_view(),     name='dashboard_stats'),
    path('api/dashboard/ordenes/',             OrdenListAdminView.as_view(),      name='dashboard_ordenes'),
    path('api/dashboard/usuarios/',            UsuarioListAdminView.as_view(),    name='dashboard_usuarios'),
    path('api/dashboard/categorias/',          CategoriaListCreateView.as_view(), name='dashboard_categorias'),
    path('api/dashboard/categorias/<int:pk>/', CategoriaDetailView.as_view(),     name='dashboard_categoria_detail'),
    path('api/dashboard/productos/',           ProductoListCreateView.as_view(),  name='dashboard_productos'),
    path('api/dashboard/productos/<int:pk>/',  ProductoDetailView.as_view(),      name='dashboard_producto_detail'),
    
    # 2. INCLUIMOS LAS RUTAS DEL ROUTER EN EL DASHBOARD
    path('api/dashboard/', include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)