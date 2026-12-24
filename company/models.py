from django.db import models


class Category(models.Model):
    name = models.CharField("Назва", max_length=100, unique=True)

    def __str__(self):
        return self.name


class Manufacturer(models.Model):
    name = models.CharField("Назва", max_length=100, unique=True)
    country = models.CharField("Країна", max_length=60, blank=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField("Назва", max_length=150)
    price = models.DecimalField("Ціна, грн", max_digits=10, decimal_places=2)
    discount = models.PositiveSmallIntegerField("Знижка, %", default=0)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    manufacturer = models.ForeignKey(Manufacturer, on_delete=models.PROTECT, related_name="products")

    def __str__(self):
        return self.name
