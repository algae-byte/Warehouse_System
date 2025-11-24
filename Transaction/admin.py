from django.contrib import admin
from django import forms
from django.contrib.contenttypes.models import ContentType

from .models import Transaction, TransactionItems, TransactionType


class TransactionAdminForm(forms.ModelForm):
	class Meta:
		model = Transaction
		fields = '__all__'

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		allowed = ['customer', 'outlet', 'supplier', 'warehouse']
		self.fields['source_content_type'].queryset = ContentType.objects.filter(model__in=allowed)
		self.fields['destination_content_type'].queryset = ContentType.objects.filter(model__in=allowed)

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
	form = TransactionAdminForm
	list_display = ('id', 'transactionType', 'source_display', 'destination_display', 'created_at', 'updated_at', 'is_deleted')

	def source_display(self, obj):
		return f"{obj.source_content_type}({obj.source_object_id})" if obj.source_content_type_id and obj.source_object_id else '-'
	source_display.short_description = 'Source'

	def destination_display(self, obj):
		return f"{obj.destination_content_type}({obj.destination_object_id})" if obj.destination_content_type_id and obj.destination_object_id else '-'
	destination_display.short_description = 'Destination'


class ItemsAdminForm(forms.ModelForm):
	class Meta:
		model = TransactionItems
		fields = '__all__'

@admin.register(TransactionItems)
class ItemsAdmin(admin.ModelAdmin):
	form = ItemsAdminForm
	list_display = ('id', 'product', 'transaction')
	

admin.site.register(TransactionType)