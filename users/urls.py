# inventario/urls.py
from django.urls import path
from . import views
from django.conf import settings           
from django.conf.urls.static import static  
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView



urlpatterns = [

    # 2. Creamos las rutas para que React inicie sesión
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('api/login/', views.iniciar_sesion, name='iniciar_sesion'),
    path('api/registro/', views.registrar_usuario, name='registrar_usuario'),
]
# NUEVO: Esto permite ver las imágenes en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)