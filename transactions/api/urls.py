from django.urls import path
from .views import TransferView, DepositView

urlpatterns = [
    path('transfer/', TransferView.as_view(), name='transfer'),
    path('deposit/', DepositView.as_view(), name='deposit'),
]
