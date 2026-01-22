from rest_framework import serializers
from transactions.models import Transaction

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['id', 'sender', 'receiver', 'amount', 'transaction_type', 'status', 'timestamp']


class TransferSerializer(serializers.Serializer):
    receiver_account_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)

class DepositSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
