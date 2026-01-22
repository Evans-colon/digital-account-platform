import pytest
from accounts.services import AccountService
from accounts.dtos import AccountCreateDTO
from django.contrib.auth.models import User

@pytest.mark.django_db
def test_create_account():
    dto = AccountCreateDTO(
        username="testuser",
        password="password123",
        email="test@example.com"
    )
    result = AccountService.create_account(dto)
    
    if not result.success:
        print(f"FAILED: {result.errors}")
    assert result.success is True
    assert result.data.username == "testuser"
    assert result.data.balance == 0
    
    assert User.objects.count() == 1
    assert User.objects.get(username="testuser").account.account_number == result.data.account_number
