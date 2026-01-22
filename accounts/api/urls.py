from django.urls import path
from .views import AccountCreateView, AccountDetailView, LoginView

urlpatterns = [
    path('register/', AccountCreateView.as_view(), name='account-register'),
    path('login/', LoginView.as_view(), name='account-login'),
    path('me/', AccountDetailView.as_view(), name='account-detail'),
]
