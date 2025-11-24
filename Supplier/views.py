from django.shortcuts import render
from .models import Supplier
from .serializers import SupplierSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics

# Create your views here.
class SupplierAPIView(generics.ListCreateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [DjangoModelPermissions]
    
class SupplierDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [DjangoModelPermissions]


