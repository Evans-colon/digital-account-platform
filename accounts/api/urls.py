from django.urls import path
from .views import AccountCreateView, AccountDetailView

urlpatterns = [
    path('register/', AccountCreateView.as_view(), name='account-register'),
    path('me/', AccountDetailView.as_view(), name='account-detail'),
]
