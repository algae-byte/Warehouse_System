from django.contrib import admin
from django import forms
from .models import Warehouse

# Register your models here.
# admin.site.register(Warehouse)

class WarehouseAdminForm(forms.ModelForm):
	class Meta:
		model = Warehouse
		fields = '__all__'

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
	form = WarehouseAdminForm
	list_display = ('id', 'name', 'address')