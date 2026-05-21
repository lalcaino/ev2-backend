# ============================================================
# PASO 1: Serializer de Categoría
# Agrega esto en inventario/serializers/CategoriaSerializer.py
# (o en el archivo de serializers que ya tengas)
# ============================================================

from rest_framework import serializers
from inventario.models import Categoria

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'slug']


# ============================================================
# PASO 2: Rutas nuevas para el dashboard
# Agrega estas líneas a inventario/urls.py
# ============================================================

# En tu urlpatterns existente, agrega:

"""
from .dashboard_views import (
    DashboardStatsView,
    OrdenListAdminView,
    UsuarioListAdminView,
    CategoriaListCreateView,
    CategoriaDetailView,
    ProductoListCreateView,
    ProductoDetailView,
)

urlpatterns += [
    # Dashboard stats
    path('api/stats/',                  DashboardStatsView.as_view(),       name='api_stats'),

    # Pedidos (admin: todos)
    path('api/ordenes/',                OrdenListAdminView.as_view(),        name='api_ordenes_admin'),

    # Usuarios
    path('api/usuarios/',               UsuarioListAdminView.as_view(),      name='api_usuarios'),

    # Categorías CRUD via API
    path('api/categorias/',             CategoriaListCreateView.as_view(),   name='api_categorias_list'),
    path('api/categorias/<int:pk>/',    CategoriaDetailView.as_view(),       name='api_categorias_detail'),

    # Reemplaza las rutas de producto existentes por estas
    # (o cambia los nombres para que no choquen):
    path('api/productos/',              ProductoListCreateView.as_view(),    name='api_productos_list'),
    path('api/productos/<int:pk>/',     ProductoDetailView.as_view(),        name='api_producto_detail'),
]
"""


# ============================================================
# PASO 3: Agrega la ruta al dashboard en App.jsx
# ============================================================

"""
// En src/App.jsx importa el Dashboard:
import Dashboard from './pages/Dashboard';

// Y agrega la ruta (protegida para superusuarios):
<Route path="/dashboard" element={<Dashboard />} />
"""


# ============================================================
# PASO 4: Instala dependencias de React si no las tienes
# ============================================================

"""
npm install chart.js react-chartjs-2
"""


# ============================================================
# PASO 5: Agregar el link al dashboard en Navbar.jsx
# Reemplaza el botón "Panel Django" por el link al dashboard:
# ============================================================

"""
// En Navbar.jsx, reemplaza:
<a href={`${API_BASE_URL}/admin/`} ...>Panel Django</a>

// Por:
<Link to="/dashboard" className="btn btn-outline-warning rounded-pill ...">
  <i className="fa-solid fa-gauge-high"></i>
  <span className="d-none d-md-inline">Dashboard</span>
</Link>
"""
