from django.shortcuts import render
from .models import Outlet
from .serializers import OutletSerializer
from rest_framework.response import Response
from rest_framework.permissions import DjangoModelPermissions
from rest_framework import generics
from rest_framework import status


# Create your views here.
class OutletAPIView(generics.ListCreateAPIView):
    queryset = Outlet.objects.all()
    serializer_class = OutletSerializer
    permission_classes = [DjangoModelPermissions]
    
class OutletDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Outlet.objects.all()
    serializer_class = OutletSerializer
    permission_classes = [DjangoModelPermissions]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        # Perform soft delete instead of hard delete
        instance.is_deleted = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)