from django.urls import path
from Transaction.views import *

app_name = 'transaction'

urlpatterns = [
    # list & create
    path('transactions/<int:transaction_id>/transactionitems/', TransactionItemView.as_view({
        'get': 'list',
        'post':'create'
    }), name= 'transaction-items-list'),

    # retrieve, update, delete
    path('transactions/<int:transaction_id>/transactionitems/<int:pk>/', TransactionItemView.as_view({
        'get': 'retrieve',
        'put':'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name= 'transaction-items-detail'),
]