from django.urls import path

from apps.orders.views.order_views import OrderCreateAPIView


urlpatterns = [
    path(
        "",
        OrderCreateAPIView.as_view(),
        name="order-create",
    ),
]
