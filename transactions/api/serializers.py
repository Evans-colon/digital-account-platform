from rest_framework import serializers

class TransferSerializer(serializers.Serializer):
    receiver_account_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)

class DepositSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
