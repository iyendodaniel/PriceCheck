from django.db import models
from django.utils.text import slugify

from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    CATEGORY_CHOICES = [
        ("grains", "Grains"),
        ("vegetables", "Vegetables"),
        ("fruits", "Fruits"),
        ("meat", "Meat"),
        ("tubers", "Tubers"),
    ]

    name = models.CharField(max_length=100, choices=CATEGORY_CHOICES, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Unit(models.Model):
    name = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="units")

    def __str__(self):
        return f"{self.name} - ({self.category.name})"


class Product(models.Model):
    trader = models.ForeignKey("users.CustomUser", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    slug = models.SlugField(blank=True, db_index=True) 
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name="products")
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, null=True, blank=True, related_name="products")
    quantity = models.PositiveIntegerField(default=1)  # use IntegerField, not FK
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=100)
    approved = models.BooleanField(default=False)
    time_stamp = models.DateTimeField(auto_now_add=True)
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        full_name = self.trader.get_full_name().strip()
        display_name = full_name if full_name else self.trader.username.capitalize()
        return f"{self.name} - {self.quantity} {self.unit.name} @ {self.price} by {display_name}"
