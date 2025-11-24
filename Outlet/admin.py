from django.contrib import admin
from .models import Outlet
from django import forms

# Register your models here.
class OutletAdminForm(forms.ModelForm):
	class Meta:
		model = Outlet
		fields = '__all__'

@admin.register(Outlet)
class OutletAdmin(admin.ModelAdmin):
	form = OutletAdminForm
	list_display = ('id', 'code', 'name', 'address')