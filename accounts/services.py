from django.contrib.auth.models import User
from django.db import transaction
from .models import Account
from .dtos import AccountCreateDTO, AccountResponseDTO, BalanceUpdateDTO
from common.dtos import ServiceResult
import uuid
import logging

logger = logging.getLogger(__name__)

class AccountService:
    @staticmethod
    def create_account(data: AccountCreateDTO) -> ServiceResult[AccountResponseDTO]:
        try:
            with transaction.atomic():
                if User.objects.filter(username=data.username).exists():
                    return ServiceResult.fail(["Username already exists"])

                user = User.objects.create_user(
                    username=data.username,
                    password=data.password,
                    email=data.email
                )

                # Generate a random account number
                account_number = str(uuid.uuid4().int)[:12] 
                
                account = Account.objects.create(
                    user=user,
                    account_number=account_number
                )

                return ServiceResult.ok(AccountResponseDTO(
                    account_number=account.account_number,
                    username=user.username,
                    balance=account.balance,
                    currency=account.currency
                ))
        except Exception as e:
            logger.error(f"Error creating account: {e}")
            return ServiceResult.fail([str(e)])

    @staticmethod
    def get_account_by_user(user_id: int) -> ServiceResult[AccountResponseDTO]:
        try:
            account = Account.objects.select_related('user').get(user_id=user_id)
            return ServiceResult.ok(AccountResponseDTO(
                account_number=account.account_number,
                username=account.user.username,
                balance=account.balance,
                currency=account.currency
            ))
        except Account.DoesNotExist:
            return ServiceResult.fail(["Account not found"])
