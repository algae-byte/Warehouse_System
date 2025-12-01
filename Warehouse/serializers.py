from rest_framework.serializers import ModelSerializer
from .models import Warehouse
from rest_framework import serializers

class WarehouseSerializer(ModelSerializer):
    class Meta:
        model = Warehouse
        fields = '__all__'

class WarehouseStockSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product_name = serializers.CharField()
    overall_stock = serializers.FloatField()
    stock_per_condition = serializers.DictField(child=serializers.FloatField())