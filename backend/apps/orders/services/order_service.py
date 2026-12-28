
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.menu.models import Dish
from apps.restaurant_tables.models import RestaurantTable
from apps.orders.models import Order, OrderItem


@transaction.atomic
def create_order(
    customer_name,
    customer_phone,
    table_id,
    items,
):
    # 1. Validate customer information
    customer_name = customer_name.strip()
    customer_phone = customer_phone.strip()

    if not customer_name:
        raise ValidationError("Customer name is required.")

    if not customer_phone:
        raise ValidationError("Customer phone is required.")

    if not isinstance(items, list) or not items:
        raise ValidationError("An order must contain at least one item.")

    # 2. Validate and combine requested quantities
    quantities = {}

    for item in items:
        if not isinstance(item, dict):
            raise ValidationError("Invalid order item.")

        dish_id = item.get("dish_id")
        quantity = item.get("quantity")

        if type(dish_id) is not int or dish_id <= 0:
            raise ValidationError("Invalid dish ID.")

        if type(quantity) is not int or quantity <= 0:
            raise ValidationError("Quantity must be a positive integer.")

        quantities[dish_id] = quantities.get(dish_id, 0) + quantity

    # 3. Lock and validate the restaurant table
    try:
        table = RestaurantTable.objects.select_for_update().get(
            pk=table_id,
            is_active=True,
        )
    except RestaurantTable.DoesNotExist:
        raise ValidationError("Selected table does not exist or is inactive.")

    # 4. Retrieve actual dish prices from PostgreSQL
    dishes = list(
        Dish.objects.select_for_update()
        .select_related("category")
        .filter(
            pk__in=quantities.keys(),
            is_active=True,
            is_available=True,
            category__is_active=True,
        )
    )

    if len(dishes) != len(quantities):
        raise ValidationError(
            "One or more dishes are unavailable or invalid."
        )

    # 5. Create the order
    order = Order.objects.create(
        customer_name=customer_name,
        customer_phone=customer_phone,
        table=table,
        status=Order.Status.PENDING_PAYMENT,
        total_amount=Decimal("0.00"),
    )

    # 6. Create order items using historical price snapshots
    order_items = []
    total_amount = Decimal("0.00")

    for dish in dishes:
        quantity = quantities[dish.pk]

        order_items.append(
            OrderItem(
                order=order,
                dish=dish,
                dish_name=dish.name,
                unit_price=dish.price,
                quantity=quantity,
            )
        )

        total_amount += dish.price * quantity

    OrderItem.objects.bulk_create(order_items)

    # 7. Save the calculated total
    order.total_amount = total_amount

    order.save(update_fields=["total_amount", "updated_at"])

    return order
