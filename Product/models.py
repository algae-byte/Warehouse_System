from django.db import models
from functions import barcode_generator

# Create your models here.
class Product(models.Model):
    code = models.CharField(max_length=20, unique=True, blank=False, default=1)
    name = models.CharField(max_length=50)
    description = models.TextField(blank=False)
    price = models.FloatField()
    barcode = models.CharField(max_length=30, unique=True, blank=True)
    sku = models.CharField(max_length=20, unique=True)
    warehouse = models.ForeignKey(
        "Warehouse.Warehouse",
        null=False,
        blank=False,
        on_delete=models.CASCADE
    )
    brand = models.ForeignKey(
        "Brand.Brand",
        null=False,
        blank=False,
        default=1,
        related_name='products',
        on_delete=models.CASCADE
    )
    is_deleted = models.BooleanField(default=False)
    img = models.ImageField(upload_to="products/", blank=True, null=True, default="placeholder.svg")

    # barcode saver
    def save(self, *args, **kwargs):
        if not self.barcode:
            for _ in range(5):
                candidate = barcode_generator()
                if not Product.objects.filter(barcode=candidate).exists():
                    self.barcode = candidate
                    break
            else:
                import uuid

                self.barcode = uuid.uuid4().hex
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.name} - sku:{self.sku} , {self.barcode}'
