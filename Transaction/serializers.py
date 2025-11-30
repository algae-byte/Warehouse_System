from rest_framework.serializers import ModelSerializer
from .models import Transaction, Type, TransactionType, TransactionItems
from Product.serializers import ProductSerializer
from rest_framework import serializers

# class TransactionItemSerializer(ModelSerializer):
#     product = ProductSerializer(read_only=True)
#     class Meta:
#         model = TransactionItems
#         fields = '__all__'

class ItemSerializer(ModelSerializer):
    id = serializers.IntegerField(required=False)
    transaction = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = TransactionItems
        fields = '__all__'
        validators = []

class TransactionSerializer(ModelSerializer):
    transaction_items = ItemSerializer(many=True)
    class Meta:
        model = Transaction
        fields = '__all__'

    def create(self, validated_data):
        items_data = validated_data.pop('transaction_items', [])

        transaction = Transaction.objects.create(**validated_data)

        for item_data in items_data:
            TransactionItems.objects.create(
                transaction=transaction,
                **item_data
            )
        return transaction
    
    def update(self, instance, validated_data):
        items_data = validated_data.pop('transaction_items', [])
        # Update transaction first
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # Track existing items
        existing_items = {item.id: item for item in instance.transaction_items.all()}

        for item_data in items_data:
            item_id = item_data.get('id', None)

            # UPDATE existing
            if item_id:
                if item_id in existing_items:
                    item = existing_items.pop(item_id)
                # item_data.pop('transaction', None)
                    for attr, value in item_data.items():
                        if attr != 'id':
                            setattr(item, attr, value)
                    item.is_deleted = False
                    item.save()
                else: 
                    continue
            # CREATE new
            else:
                TransactionItems.objects.create(transaction=instance, **item_data)

        for item in existing_items.values():
            item.is_deleted = True
            item.save(update_fields=['is_deleted'])

        # # # SOFT-DELETE removed items instead of hard delete
        # for item in existing_items.values():
        #     if hasattr(item, 'is_deleted'):
        #         item.is_deleted = True
        #         item.save(update_fields=['is_deleted'])
        #     elif hasattr(item, 'deleted'):
        #         item.deleted = True
        #         item.save(update_fields=['deleted'])
        #     else:
        #         pass
        return instance
    
    

class TypeSerializer(ModelSerializer):
    class Meta:
        model = Type
        fields = '__all__'

class TransactionTypeSerializer(ModelSerializer):
    types = TypeSerializer(many=True, read_only=True)
    class Meta:
        model = TransactionType
        fields = '__all__'