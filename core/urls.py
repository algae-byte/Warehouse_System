"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenBlacklistView
)
from Warehouse.views import WarehouseAPIView, WarehouseDetailAPIView, WarehouseStockConditionAPIView
from Product.views import ProductAPIView, ProductDetailView
from Transaction.views import TransactionView, TransactionTypeView, TransactionDetailView
from Supplier.views import SupplierAPIView, SupplierDetailAPIView
from Outlet.views import OutletAPIView, OutletDetailAPIView
from Customer.views import CustomerAPIView, CustomerDetailAPIView
from Brand.views import BrandAPIView, BrandDetailAPIView
from Forecasting.views import ForecastProductDemandAPIView, ForecastWarehouseAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),

    # JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/blacklist/', TokenBlacklistView.as_view(), name='token_blacklist'),

    # list create view
    path('api/warehouses/', WarehouseAPIView.as_view()),
    path('api/products/', ProductAPIView.as_view()),
    path('api/transactions/', TransactionView.as_view()),
    # path('api/transactionitems/', TransactionItemView.as_view()),
    path('api/transactiontypes/', TransactionTypeView.as_view()),
    path('api/suppliers/', SupplierAPIView.as_view()),
    path('api/customers/', CustomerAPIView.as_view()),
    path('api/outlet/', OutletAPIView.as_view()),
    path('api/brand/', BrandAPIView.as_view()),

    # retrieve, update, delete view
    path('api/warehouses/detail/<int:pk>/', WarehouseDetailAPIView.as_view()),
    path('api/products/detail/<int:pk>/', ProductDetailView.as_view()),

    path('api/transactions/detail/<int:pk>/', TransactionDetailView.as_view()),
    # path('api/transactionitems/detail/<int:pk>/', TransactionItemDetailView.as_view()),

    path('api/suppliers/detail/<int:pk>/', SupplierDetailAPIView.as_view()),
    path('api/customers/detail/<int:pk>/', CustomerDetailAPIView.as_view()),
    path('api/outlet/detail/<int:pk>/', OutletDetailAPIView.as_view()),
    path('api/brand/detail/<int:pk>/', BrandDetailAPIView.as_view()),

    # transactions nested
    path('api/', include('Transaction.urls')),

    # warehouse stock
    path('api/warehouse/<int:warehouse_id>/stock/', WarehouseStockConditionAPIView.as_view()),

    # forecast
    path("api/forecast/product/<int:product_id>/", ForecastProductDemandAPIView.as_view()),
    path("api/forecast/warehouse/<int:warehouse_id>/", ForecastWarehouseAPIView.as_view()),

] + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)