import mercadopago
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.db import transaction

# Importa tus modelos
from users.models import Usuario
from pedidos.models import Orden, ItemOrden
from inventario.models import Producto

import mercadopago
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.db import transaction

# Importa tus modelos
from users.models import Usuario
from pedidos.models import Orden, ItemOrden
from inventario.models import Producto

@api_view(['POST'])
def procesar_orden(request):
    data = request.data
    cliente_data = data.get('cliente', {})
    productos_data = data.get('productos', [])
    
    try:
        with transaction.atomic():
            # 1. Manejar el Usuario
            email_cliente = cliente_data.get('email', '').strip().lower()
            usuario, _ = Usuario.objects.get_or_create(
                email=email_cliente,
                defaults={
                    'username': email_cliente,
                    'first_name': cliente_data.get('nombre', ''),
                    'last_name': cliente_data.get('apellidos', '')
                }
            )

            # 2. Crear la Orden
            orden = Orden.objects.create(
                usuario=usuario,
                total_clp=0, 
                estado='PENDIENTE',
                nombres=f"{cliente_data.get('nombre', '')} {cliente_data.get('apellidos', '')}".strip(),
                email=email_cliente,
                telefono=cliente_data.get('telefono', ''),
                direccion=cliente_data.get('direccion', ''),
                detalle_domicilio=cliente_data.get('detalle_domicilio', ''),
                region=cliente_data.get('region', ''),
                comuna=cliente_data.get('comuna', ''),
                medio_pago='Mercado Pago'
            )

            # 3. Preparar lista para Mercado Pago y registrar productos
            items_mercadopago = []
            acumulador_total = 0
            
            for item in productos_data:
                producto = Producto.objects.get(id=item['producto_id'])
                cantidad = int(item['cantidad'])
                precio_unitario = int(float(item['precio'])) 
                
                ItemOrden.objects.create(
                    orden=orden,
                    producto=producto,
                    cantidad=cantidad,
                    precio_unitario=precio_unitario
                )

                items_mercadopago.append({
                    "id": str(producto.id),
                    "title": str(item.get('nombre') or producto.nombre),
                    "quantity": cantidad,
                    "unit_price": precio_unitario,
                    "currency_id": "CLP",
                })
                
                acumulador_total += (precio_unitario * cantidad)

            # 4. Agregar Envío BlueExpress
            costo_envio = 0 
            items_mercadopago.append({
                "title": "Envío BlueExpress Standard",
                "quantity": 1,
                "unit_price": costo_envio,
                "currency_id": "CLP",
            })
            
            orden.total_clp = acumulador_total + costo_envio
            orden.save()

            # 5. Configurar SDK de Mercado Pago
            sdk = mercadopago.SDK("APP_USR-5926888836379494-032519-b2adc8c81905813467de0ceceac0ae22-3292647325")

            preference_data = {
                "items": items_mercadopago,
                "notification_url": "https://pelican-ventricle-cufflink.ngrok-free.dev/api/webhook/mp/",  #ACTUALIZAR CON LA URL GENERADA DE NGROK (ngrok http 8000)
                # ESTA ES LA LÍNEA QUE CAMBIA EL NOMBRE EN EL RESUMEN
                "statement_descriptor": "Haste", 
                "back_urls": {
                    "success": "http://localhost:5173/pago-exitoso",
                    "failure": "http://localhost:5173/checkout",
                    "pending": "http://localhost:5173/pago-pendiente"
                },
                "external_reference": str(orden.id),
                "binary_mode": True,
                "payer": {
                    "name": cliente_data.get('nombre', ''),
                    "surname": cliente_data.get('apellidos', ''),
                    "email": email_cliente,
                }
            }

            preference_response = sdk.preference().create(preference_data)
            
            if preference_response["status"] == 201:
                return Response({
                    "id": preference_response["response"]["id"],
                    "init_point": preference_response["response"]["init_point"],
                    "orden_id": orden.id
                }, status=status.HTTP_201_CREATED)
            else:
                raise Exception(f"Error de Mercado Pago: {preference_response['response']}")

    except Exception as e:
        print(f"Error Crítico: {str(e)}")
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)