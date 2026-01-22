from django.urls import path
from .views import TransferView, DepositView, TransactionListView

urlpatterns = [
    path('', TransactionListView.as_view(), name='transaction-list'),
    path('transfer/', TransferView.as_view(), name='transfer'),
    path('deposit/', DepositView.as_view(), name='deposit'),
]
