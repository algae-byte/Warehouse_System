# Forecasting/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.contenttypes.models import ContentType
from django.shortcuts import get_object_or_404

from Product.models import Product
from Warehouse.models import Warehouse
from Transaction.models import TransactionItems, Status
from .forecast import forecast_next_week_product, forecast_next_week_warehouse

class ForecastProductDemandAPIView(APIView):
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)

        # Generate forecast for this product in all warehouses
        forecasts = []
        for warehouse in Warehouse.objects.all():
            prediction = forecast_next_week_warehouse(warehouse.id, product.id)
            forecasts.append({
                "warehouse_id": warehouse.id,
                "warehouse_name": warehouse.name,
                "forecast_next_week": prediction
            })

        return Response({
            "product_id": product.id,
            "product_name": product.name,
            "forecasts_per_warehouse": forecasts
        })


class ForecastWarehouseAPIView(APIView):
    def get(self, request, warehouse_id):
        warehouse = get_object_or_404(Warehouse, id=warehouse_id)
        forecasts = []

        for product in Product.objects.all():
            prediction = forecast_next_week_warehouse(warehouse.id, product.id)
            forecasts.append({
                "product_id": product.id,
                "product_name": product.name,
                "forecast_next_week": prediction
            })

        return Response({
            "warehouse_id": warehouse.id,
            "warehouse_name": warehouse.name,
            "forecasts": forecasts
        })
