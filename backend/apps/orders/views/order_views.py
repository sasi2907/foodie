from django.core.exceptions import ValidationError as DjangoValidationError

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.orders.serializers.order_serializer import OrderCreateSerializer
from apps.orders.services.order_service import create_order


class OrderCreateAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = OrderCreateSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        try:
            order = create_order(**serializer.validated_data)

        except DjangoValidationError as error:
            detail = getattr(error, "messages", [str(error)])

            return Response(
                {"detail": detail},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "message": "Order created successfully.",
                "order_number": str(order.order_number),
                "customer_name": order.customer_name,
                "table_number": order.table.table_number,
                "total_amount": str(order.total_amount),
                "status": order.status,
                "items": [
                    {
                        "dish_name": item.dish_name,
                        "quantity": item.quantity,
                        "unit_price": str(item.unit_price),
                        "line_total": str(item.line_total),
                    }
                    for item in order.items.all()
                ],
            },
            status=status.HTTP_201_CREATED,
        )
