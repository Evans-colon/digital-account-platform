import pytest
from transactions.services import TransactionService
from transactions.dto import TransferDTO
from accounts.models import Account
from django.contrib.auth.models import User
from decimal import Decimal

@pytest.mark.django_db
def test_transfer_success():
    # Setup
    u1 = User.objects.create_user(username="u1", password="p1")
    a1 = Account.objects.create(user=u1, account_number="ACC1", balance=Decimal('100.00'))
    
    u2 = User.objects.create_user(username="u2", password="p2")
    a2 = Account.objects.create(user=u2, account_number="ACC2", balance=Decimal('50.00'))

    dto = TransferDTO(
        sender_account_number="ACC1",
        receiver_account_number="ACC2",
        amount=Decimal('30.00')
    )

    result = TransactionService.process_transfer(dto)

    assert result.success is True
    assert result.data.status == "COMPLETED"
    
    a1.refresh_from_db()
    a2.refresh_from_db()

    assert a1.balance == Decimal('70.00')
    assert a2.balance == Decimal('80.00')

@pytest.mark.django_db
def test_transfer_insufficient_funds():
    u1 = User.objects.create_user(username="u3", password="p3")
    a1 = Account.objects.create(user=u1, account_number="ACC3", balance=Decimal('10.00'))
    
    u2 = User.objects.create_user(username="u4", password="p4")
    a2 = Account.objects.create(user=u2, account_number="ACC4", balance=Decimal('50.00'))

    dto = TransferDTO(
        sender_account_number="ACC3",
        receiver_account_number="ACC4",
        amount=Decimal('30.00')
    )

    result = TransactionService.process_transfer(dto)

    assert result.success is False
    assert "Insufficient funds" in result.errors
    
    a1.refresh_from_db()
    assert a1.balance == Decimal('10.00')
