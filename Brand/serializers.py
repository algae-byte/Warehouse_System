from rest_framework.serializers import ModelSerializer
from .models import Brand
from Product.serializers import ProductSerializer

class BrandSerializer(ModelSerializer):
    products = ProductSerializer(many=True, read_only=True)
    class Meta:
        model = Brand
        fields = '__all__'