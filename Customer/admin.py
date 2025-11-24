from django.contrib import admin
from .models import Customer
from django import forms

# Register your models here.
class CustomerAdminForm(forms.ModelForm):
	class Meta:
		model = Customer
		fields = '__all__'

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
	form = CustomerAdminForm
	list_display = ('id', 'full_name', 'email')