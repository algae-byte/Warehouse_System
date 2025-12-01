from django.shortcuts import render
from .models import Warehouse
from .serializers import WarehouseSerializer, WarehouseStockSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics, status
from rest_framework.views import APIView
from Transaction.models import TransactionItems, Type, Status, Condition_Choices

# Create your views here.
class WarehouseAPIView(generics.ListCreateAPIView):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [DjangoModelPermissions]

class WarehouseDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [DjangoModelPermissions]

    def destroy(self):
        instance = self.get_object()
        instance.is_deleted = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

class WarehouseStockConditionAPIView(APIView):
    def get(self, request, warehouse_id):
        # warehouse_ct = ContentType.objects.get(app_label='Warehouse', model='warehouse')
        product_id_filter = request.query_params.get('product_id', None)

        items = TransactionItems.objects.select_related('transaction', 'product')

        if product_id_filter:
            items = items.filter(product_id=product_id_filter)

        stock_data = {}

        for item in items:
            transaction = item.transaction
            product = item.product

            # only consider processed or delivered transactions
            if transaction.status not in [Status.PROCESSED, Status.DELIVERED]:
                continue

            # determine stock effect based on transaction type
            if transaction.transactionType.name in [Type.RECEIVING, Type.ADJUSTMENT]:
                # inbound
                if transaction.destination_object_id == warehouse_id:
                    effect = item.quantity
                else:
                    effect = 0

            elif transaction.transactionType.name == Type.ADJUSTMENT:
                # outbound
                if transaction.source_object_id == warehouse_id:
                    effect = -item.quantity

            elif transaction.transactionType.name in [Type.DELIVERY, Type.PULLOUT]:
                # outbound
                if transaction.source_object_id == warehouse_id:
                    effect = -item.quantity
                else:
                    effect = 0

            elif transaction.transactionType.name == Type.TRANSFER:
                if transaction.source_object_id == warehouse_id:
                    effect = -item.quantity
                elif transaction.destination_object_id == warehouse_id:
                    effect = item.quantity
                else:
                    effect = 0
            else:
                effect = 0

            pid = product.id
            cond = item.condition

            if pid not in stock_data:
                stock_data[pid] = {
                    "product_id": pid,
                    "product_name": product.name,
                    "overall_stock": 0,
                    "stock_per_condition": {c: 0 for c in Condition_Choices.values}
                }

            stock_data[pid]["stock_per_condition"][cond] += effect
            stock_data[pid]["overall_stock"] += effect

        # negative stock to 0
        for pid in stock_data:
            stock_data[pid]["overall_stock"] = max(0, stock_data[pid]["overall_stock"])
            for c in stock_data[pid]["stock_per_condition"]:
                stock_data[pid]["stock_per_condition"][c] = max(0, stock_data[pid]["stock_per_condition"][c])

        # Serialize and return
        data = list(stock_data.values())
        serializer = WarehouseStockSerializer(data, many=True)
        return Response(serializer.data)