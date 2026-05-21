import mercadopago
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from pedidos.models import Orden

SDK = mercadopago.SDK("APP_USR-5926888836379494-032519-b2adc8c81905813467de0ceceac0ae22-3292647325")

@api_view(['POST'])
def webhook_mercadopago(request):
    data = request.data

    tipo       = data.get('type') or request.GET.get('type')
    payment_id = data.get('data', {}).get('id') or request.GET.get('data.id')

    print(f"[Webhook MP] tipo={tipo} payment_id={payment_id}")

    if tipo != 'payment' or not payment_id:
        return Response({'status': 'ignorado'}, status=status.HTTP_200_OK)

    try:
        payment_response = SDK.payment().get(payment_id)
        payment          = payment_response['response']
        estado_mp        = payment.get('status')
        orden_id         = payment.get('external_reference')

        print(f"[Webhook MP] orden_id={orden_id} estado_mp={estado_mp}")

        if not orden_id:
            return Response({'error': 'sin external_reference'}, status=status.HTTP_200_OK)

        orden = Orden.objects.get(id=int(orden_id))

        if estado_mp == 'approved' and orden.estado != 'PAGADA':
            orden.estado = 'PAGADA'
            orden.save()

            # Descontar stock de cada producto
            for item in orden.items.all():
                producto       = item.producto
                producto.stock = max(0, producto.stock - item.cantidad)
                producto.save()
                print(f"[Webhook MP] Stock {producto.nombre}: -{item.cantidad} → {producto.stock}")

        elif estado_mp == 'rejected':
            orden.estado = 'CANCELADA'
            orden.save()

        print(f"[Webhook MP] Orden #{orden.id} → {orden.estado}")

    except Orden.DoesNotExist:
        print(f"[Webhook MP] Orden {orden_id} no encontrada")
        return Response({'error': 'orden no encontrada'}, status=status.HTTP_200_OK)

    except Exception as e:
        print(f"[Webhook MP] Error: {str(e)}")
        return Response({'error': str(e)}, status=status.HTTP_200_OK)

    return Response({'status': 'ok'}, status=status.HTTP_200_OK)
