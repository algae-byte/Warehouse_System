from django.shortcuts import render
from .models import Supplier
from .serializers import SupplierSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics
from rest_framework import status

# Create your views here.
class SupplierAPIView(generics.ListCreateAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [DjangoModelPermissions]
    
class SupplierDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [DjangoModelPermissions]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        # Perform soft delete instead of hard delete
        instance.is_deleted = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


