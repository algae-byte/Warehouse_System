from django.shortcuts import render
from .models import Transaction, TransactionItems, TransactionType
from .serializers import TransactionSerializer, TransactionItemSerializer, TransactionTypeSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics

# Create your views here.
class TransactionView(generics.ListCreateAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [DjangoModelPermissions] #for permissions
class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [DjangoModelPermissions] 

class TransactionItemView(generics.ListCreateAPIView):
    queryset = TransactionItems.objects.all()
    serializer_class = TransactionItemSerializer
    permission_classes = [DjangoModelPermissions]
class TransactionItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TransactionItems.objects.all()
    serializer_class = TransactionItemSerializer
    permission_classes = [DjangoModelPermissions]  

class TransactionTypeView(generics.ListCreateAPIView):
    queryset = TransactionType.objects.all()
    serializer_class = TransactionTypeSerializer
    permission_classes = [DjangoModelPermissions]