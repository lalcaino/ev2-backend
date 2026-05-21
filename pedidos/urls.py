# inventario/urls.py
from django.urls import path
from .views import *
from django.conf import settings           
from django.conf.urls.static import static  
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from pedidos.views.webhook_mp import webhook_mercadopago


urlpatterns = [

    path('api/carrito/', MiCarritoView.as_view(), name='api_mi_carrito'),
    path('api/carrito/agregar/', AgregarAlCarritoView.as_view(), name='api_carrito_agregar'),
    # 2. Creamos las rutas para que React inicie sesión
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('api/ordenes/', procesar_orden, name='procesar_orden'),
    path('api/ordenes/usuario/<int:usuario_id>/', OrdenesUsuarioListView.as_view(), name='ordenes-usuario'),
    path('api/ordenes/<int:pk>/', DetalleOrdenView.as_view()),
    path('api/webhook/mp/', webhook_mercadopago, name='webhook_mp'),
    # MERCADO PAGO
    path('ordenes/<int:orden_id>/pagar/', generar_preferencia_mp)
    

]
# NUEVO: Esto permite ver las imágenes en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)