from django.db import models

# Create your models here.

class Warehouse(models.Model):
    name = models.CharField(
        max_length=50,
        blank=False
    )
    address = models.CharField(
        max_length=100,
        blank=True
    )
    description = models.TextField(
        max_length=100,
        blank=True
    )
    # capacity = models.DecimalField(blank=True, null=True, max_digits=10, decimal_places=2)
    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.name} loc:{self.address} '
    