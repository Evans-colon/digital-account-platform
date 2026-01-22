from pydantic import BaseModel
from decimal import Decimal
from typing import Optional

class TransferDTO(BaseModel):
    sender_account_number: str
    receiver_account_number: str
    amount: Decimal

class DepositDTO(BaseModel):
    account_number: str
    amount: Decimal

class TransactionResponseDTO(BaseModel):
    transaction_id: int
    status: str
    amount: Decimal
    timestamp: str
