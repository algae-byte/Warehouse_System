from django.shortcuts import render
from .models import Warehouse
from .serializers import WarehouseSerializer, WarehouseStockSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics, status
from rest_framework.views import APIView
from Transaction.models import TransactionItems, Type, Status, Condition_Choices
from django.shortcuts import get_object_or_404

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
        # make sure warehouse exists
        warehouse = get_object_or_404(Warehouse, id=warehouse_id)
        product_filter = request.query_params.get('product', None)
        items = TransactionItems.objects.select_related('transaction', 'product')

        if product_filter:
            items = items.filter(product_id=product_filter)
        stock_data = {}

        for item in items:
            t = item.transaction
            p = item.product

            # only consider processed or delivered transactions
            if t.status not in [Status.PROCESSED, Status.DELIVERED]:
                continue

            # calculate stock effect based on type
            effect = 0
            if t.transactionType.name in [Type.RECEIVING, Type.ADJUSTMENT]:
                # inbound to warehouse
                if t.destination_object_id == warehouse_id:
                    effect = item.quantity
            elif t.transactionType.name in [Type.DELIVERY, Type.PULLOUT]:
                # outbound from warehouse
                if t.source_object_id == warehouse_id:
                    effect = -item.quantity
            elif t.transactionType.name == Type.TRANSFER:
                if t.source_object_id == warehouse_id:
                    effect = -item.quantity
                elif t.destination_object_id == warehouse_id:
                    effect = item.quantity

            pid = p.id
            cond = item.condition

            if pid not in stock_data:
                stock_data[pid] = {
                    "product_id": pid,
                    "product_name": p.name,
                    "overall_stock": 0,
                    "stock_per_condition": {c: 0 for c in Condition_Choices.values}
                }
            stock_data[pid]["stock_per_condition"][cond] += effect
            stock_data[pid]["overall_stock"] += effect

        # prevent negative stock
        for pid in stock_data:
            stock_data[pid]["overall_stock"] = max(0, stock_data[pid]["overall_stock"])
            for c in stock_data[pid]["stock_per_condition"]:
                stock_data[pid]["stock_per_condition"][c] = max(0, stock_data[pid]["stock_per_condition"][c])

        serializer = WarehouseStockSerializer(list(stock_data.values()), many=True)
        return Response(serializer.data)