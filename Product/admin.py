from django.contrib import admin
from .models import Product
from django import forms

# Register your models here.
class ProductAdminForm(forms.ModelForm):
	class Meta:
		model = Product
		fields = '__all__'

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	form = ProductAdminForm
	list_display = ('id', 'code', 'name', 'price', 'brand')