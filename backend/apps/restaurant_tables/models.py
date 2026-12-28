from django.core.validators import MinValueValidator
from django.db import models


class RestaurantTable(models.Model):

    table_number = models.PositiveSmallIntegerField(
        unique=True,
        validators=[MinValueValidator(1)],
    )

    capacity = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1)],
        default=2,
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["table_number"]
        verbose_name = "Restaurant Table"
        verbose_name_plural = "Restaurant Tables"

    def __str__(self):
        return f"Table {self.table_number}"
