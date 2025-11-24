from rest_framework.serializers import ModelSerializer
from .models import Transaction, Type, TransactionType, TransactionItems

class TransactionSerializer(ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'

class TransactionTypeSerializer(ModelSerializer):
    class Meta:
        model = TransactionType
        fields = '__all__'

class TransactionItemSerializer(ModelSerializer):
    class Meta:
        model = TransactionItems
        fields = '__all__'

class TypeSerializer(ModelSerializer):
    class Meta:
        model = Type
        fields = '__all__'
