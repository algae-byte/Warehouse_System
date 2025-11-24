from django.contrib import admin
from .models import Brand
from django import forms

# Register your models here.
class BrandAdminForm(forms.ModelForm):
	class Meta:
		model = Brand
		fields = '__all__'

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
	form = BrandAdminForm
	list_display = ('id', 'name')