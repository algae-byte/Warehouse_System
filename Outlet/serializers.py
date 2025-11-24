from rest_framework.serializers import ModelSerializer
from .models import Outlet

class OutletSerializer(ModelSerializer):
    class Meta:
        model = Outlet
        fields = '__all__'