from django.contrib import admin
from .models import Forecast
from .serializers import ForecastSerializer
from django import forms


# Register your models here.
class ForecastAdminForm(forms.ModelForm):
	class Meta:
		model = Forecast
		fields = '__all__'