from django.db import models
from Product.models import Product
from Warehouse.models import Warehouse

from django.utils import timezone

class Forecast(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='forecasts')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='forecasts')
    week_start = models.DateField()  # start date of forecasted week
    quantity_forecasted = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    forecast_as_of = models.DateTimeField(default=timezone.now)  # when this forecast was made

    class Meta:
        unique_together = ['product', 'warehouse', 'week_start', 'forecast_as_of']
        ordering = ['week_start']

    def __str__(self):
        return f"{self.product.name} @ {self.warehouse.name}: {self.quantity_forecasted}"