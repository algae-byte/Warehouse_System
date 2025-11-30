from django.shortcuts import render
from .models import Transaction, TransactionItems, TransactionType
from .serializers import TransactionSerializer, TransactionTypeSerializer, ItemSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework import status

# Create your views here.
class TransactionView(generics.ListCreateAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [DjangoModelPermissions]

class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [DjangoModelPermissions]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        # Perform soft delete instead of hard delete
        instance.is_deleted = True
        instance.save()  # This will trigger the model's save method to update related items
        return Response(status=status.HTTP_204_NO_CONTENT)

class TransactionItemView(ModelViewSet):
    serializer_class = ItemSerializer
    permission_classes = [DjangoModelPermissions]

    def get_queryset(self):
        transaction_id = self.kwargs.get('transaction_id')
        queryset = TransactionItems.objects.all()
        if transaction_id:
            queryset = queryset.filter(transaction_id=transaction_id)
        else:
            queryset = queryset.filter(is_deleted=False)
        return queryset

    def get_object(self):
        queryset = self.get_queryset()
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        filter_kwargs = {self.lookup_field: self.kwargs[lookup_url_kwarg]}
        obj = queryset.filter(**filter_kwargs).first()
        if obj is None:
            from django.core.exceptions import ObjectDoesNotExist
            raise ObjectDoesNotExist(f"{self.__class__.__name__} object does not exist.")
        self.check_object_permissions(self.request, obj)
        return obj

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        # Perform soft delete instead of hard delete
        instance.is_deleted = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

class TransactionTypeView(generics.ListCreateAPIView):
    queryset = TransactionType.objects.all()
    serializer_class = TransactionTypeSerializer
    permission_classes = [DjangoModelPermissions]