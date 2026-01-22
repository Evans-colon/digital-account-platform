from django.db import transaction
from accounts.models import Account
from transactions.models import Transaction
from transactions.dto import TransferDTO, TransactionResponseDTO, DepositDTO
from common.dtos import ServiceResult
from common.kafka import KafkaEventProducer
import logging
from decimal import Decimal

logger = logging.getLogger(__name__)

class TransactionService:
    @staticmethod
    def process_transfer(data: TransferDTO) -> ServiceResult[TransactionResponseDTO]:
        try:
            with transaction.atomic():
                # Lock rows to prevent race conditions
                sender = Account.objects.select_for_update().filter(account_number=data.sender_account_number).first()
                receiver = Account.objects.select_for_update().filter(account_number=data.receiver_account_number).first()

                if not sender:
                    return ServiceResult.fail(["Sender account not found"])
                if not receiver:
                    return ServiceResult.fail(["Receiver account not found"])
                
                if sender.balance < data.amount:
                    return ServiceResult.fail(["Insufficient funds"])

                # Perform update
                sender.balance -= data.amount
                receiver.balance += data.amount
                sender.save()
                receiver.save()

                # Record Transaction
                txn = Transaction.objects.create(
                    sender=sender,
                    receiver=receiver,
                    amount=data.amount,
                    transaction_type='TRANSFER',
                    status='COMPLETED'
                )

                # Emit Kafka Event
                event_data = {
                    "event_type": "TRANSFER_COMPLETED",
                    "transaction_id": txn.id,
                    "sender": sender.account_number,
                    "receiver": receiver.account_number,
                    "amount": str(data.amount),
                    "timestamp": str(txn.timestamp)
                }
                KafkaEventProducer.send_event('transaction-events', event_data)

                return ServiceResult.ok(TransactionResponseDTO(
                    transaction_id=txn.id,
                    status=txn.status,
                    amount=txn.amount,
                    timestamp=str(txn.timestamp)
                ))

        except Exception as e:
            logger.error(f"Transfer failed: {e}")
            return ServiceResult.fail([str(e)])

    @staticmethod
    def process_deposit(data: DepositDTO) -> ServiceResult[TransactionResponseDTO]:
        try:
            with transaction.atomic():
                account = Account.objects.select_for_update().filter(account_number=data.account_number).first()
                if not account:
                    return ServiceResult.fail(["Account not found"])
                
                account.balance += data.amount
                account.save()
                
                txn = Transaction.objects.create(
                    receiver=account,
                    amount=data.amount,
                    transaction_type='DEPOSIT',
                    status='COMPLETED'
                )
                
                event_data = {
                    "event_type": "DEPOSIT_COMPLETED",
                    "transaction_id": txn.id,
                    "account": account.account_number,
                    "amount": str(data.amount),
                    "timestamp": str(txn.timestamp)
                }
                KafkaEventProducer.send_event('transaction-events', event_data)

                return ServiceResult.ok(TransactionResponseDTO(
                    transaction_id=txn.id,
                    status=txn.status,
                    amount=txn.amount,
                    timestamp=str(txn.timestamp)
                ))
        except Exception as e:
             logger.error(f"Deposit failed: {e}")
             return ServiceResult.fail([str(e)])
