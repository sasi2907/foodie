
from django.contrib import admin

from .models import Category, Dish


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "slug",
        "display_order",
        "is_active",
    )

    list_filter = ("is_active",)

    search_fields = ("name",)

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = ("display_order", "name")


# Dish

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "category",
        "price",
        "is_vegetarian",
        "is_available",
        "is_active",
    )

    list_filter = (
        "category",
        "is_vegetarian",
        "is_available",
        "is_active",
    )

    search_fields = (
        "name",
        "ingredients",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = ("category__display_order", "name")
