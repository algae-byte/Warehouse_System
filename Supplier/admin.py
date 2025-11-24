from django.contrib import admin
from .models import Supplier
from django import forms

# Register your models here.
class SupplierAdminForm(forms.ModelForm):
	class Meta:
		model = Supplier
		fields = '__all__'

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
	form = SupplierAdminForm
	list_display = ('id', 'name', 'address')