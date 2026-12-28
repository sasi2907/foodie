from rest_framework import serializers


class OrderItemInputSerializer(serializers.Serializer):

    dish_id = serializers.IntegerField(min_value=1)

    quantity = serializers.IntegerField(min_value=1)


class OrderCreateSerializer(serializers.Serializer):

    customer_name = serializers.CharField(
        max_length=100,
        trim_whitespace=True,
    )

    customer_phone = serializers.RegexField(
        regex=r"^\+?[0-9]{7,15}$",
        max_length=16,
    )

    table_id = serializers.IntegerField(min_value=1)

    items = OrderItemInputSerializer(
        many=True,
        allow_empty=False,
    )

    def validate_customer_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Customer name cannot be empty."
            )

        return value

    def validate_items(self, value):
        if len(value) > 50:
            raise serializers.ValidationError(
                "An order cannot contain more than 50 different items."
            )

        return value
