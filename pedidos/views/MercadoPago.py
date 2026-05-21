import mercadopago
from rest_framework.decorators import api_view
from rest_framework.response import Response
from pedidos.models import Orden # Asegúrate de que la ruta sea correcta

@api_view(['POST'])
def generar_preferencia_mp(request, orden_id):
    # 1. Autenticación con tu Access Token
    sdk = mercadopago.SDK("APP_USR-5926888836379494-032519-b2adc8c81905813467de0ceceac0ae22-3292647325")

    try:
        # 2. Buscamos la orden
        orden = Orden.objects.get(id=orden_id)

        # 3. Construimos la lista de productos dinámicamente
        items_para_mp = []
        
        # Usamos .items.all() gracias al related_name='items' que definiste
        for item in orden.items.all():
            items_para_mp.append({
                "title": item.producto.nombre,       # Nombre real del producto
                "quantity": int(item.cantidad),      # Cantidad comprada
                "unit_price": float(item.precio_unitario), # Precio congelado en la orden
                "currency_id": "CLP"                 # Moneda
            })

        # 4. Configuramos la preferencia
        preference_data = {
            "items": items_para_mp,
            "back_urls": {
                "success": "http://localhost:5173/pago-exitoso",
                "failure": "http://localhost:5173/pago-fallido",
                "pending": "http://localhost:5173/pago-pendiente"
            },
            "auto_return": "approved",
            "binary_mode": True, # Opcional: solo acepta pagos aprobados o rechazados (sin estados pendientes largos)
        }

        # 5. Crear la preferencia en Mercado Pago
        preference_response = sdk.preference().create(preference_data)
        preferencia = preference_response["response"]

        # 6. Respuesta para el frontend
        return Response({
            "id": preferencia["id"],
            "init_point": preferencia["init_point"]
        })

    except Orden.DoesNotExist:
        return Response({"error": "La orden no existe en la base de datos."}, status=404)
    except Exception as e:
        print(f"Error MP: {str(e)}") # Útil para debuggear en consola
        return Response({"error": "Error interno al procesar con Mercado Pago"}, status=500)