
from django.contrib import admin

from .models import RestaurantTable


@admin.register(RestaurantTable)
class RestaurantTableAdmin(admin.ModelAdmin):

    list_display = (
        "table_number",
        "capacity",
        "is_active",
        "created_at",
    )

    list_filter = ("is_active",)

    search_fields = ("table_number",)

    ordering = ("table_number",)
