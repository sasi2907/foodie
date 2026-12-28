from django.core.validators import MinValueValidator
from django.db import models

# Main Category Model

class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    slug = models.SlugField(
        max_length=120,
        unique=True,
    )

    description = models.TextField(
        blank=True,
    )

    image = models.ImageField(
        upload_to="menu/categories/",
        blank=True,
        null=True,
    )

    display_order = models.PositiveSmallIntegerField(
        default=0,
    )

    is_active = models.BooleanField(
        default=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Menu Category"
        verbose_name_plural = "Menu Categories"

    def __str__(self):
        return self.name

# Dish Model

class Dish(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="dishes",
    )

    name = models.CharField(max_length=150)

    slug = models.SlugField(
        max_length=170,
        unique=True,
    )

    description = models.TextField(blank=True)

    ingredients = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
    )

    image = models.ImageField(
        upload_to="menu/dishes/",
        blank=True,
        null=True,
    )

    is_available = models.BooleanField(default=True)

    is_active = models.BooleanField(default=True)

    is_vegetarian = models.BooleanField(default=False)

    preparation_time = models.PositiveSmallIntegerField(
        help_text="Estimated preparation time in minutes.",
        default=15,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["category__display_order", "name"]
        verbose_name = "Dish"
        verbose_name_plural = "Dishes"

    def __str__(self):
        return self.name
