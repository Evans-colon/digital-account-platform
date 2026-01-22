from pydantic import BaseModel
from decimal import Decimal
from typing import Optional

class AccountCreateDTO(BaseModel):
    username: str
    password: str
    email: str

class AccountResponseDTO(BaseModel):
    account_number: str
    username: str
    balance: Decimal
    currency: str

class BalanceUpdateDTO(BaseModel):
    account_id: int
    amount: Decimal
