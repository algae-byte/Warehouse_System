from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from .models import Forecast

class ForecastSerializer(ModelSerializer):
    class Meta:
        model = Forecast
        fields = "__all__"