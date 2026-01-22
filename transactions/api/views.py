from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import TransferSerializer, DepositSerializer, TransactionSerializer
from transactions.models import Transaction
from django.db.models import Q
from transactions.services import TransactionService
from transactions.dto import TransferDTO, DepositDTO
from accounts.models import Account

class TransferView(APIView):
    def post(self, request):
        if not request.user.is_authenticated:
             return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

        serializer = TransferSerializer(data=request.data)
        if serializer.is_valid():
            try:
                sender_account = request.user.account
            except Account.DoesNotExist:
                 return Response({"error": "User has no account"}, status=status.HTTP_400_BAD_REQUEST)

            dto = TransferDTO(
                sender_account_number=sender_account.account_number,
                receiver_account_number=serializer.validated_data['receiver_account_number'],
                amount=serializer.validated_data['amount']
            )
            
            result = TransactionService.process_transfer(dto)
            if result.success:
                return Response(result.data.model_dump(), status=status.HTTP_200_OK)
            return Response({"errors": result.errors}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DepositView(APIView):
    def post(self, request):
        # Allow unauthorized deposits? For now assume authenticated for simplicity or admin
        if not request.user.is_authenticated:
             return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        
        serializer = DepositSerializer(data=request.data)
        if serializer.is_valid():
            try:
                account = request.user.account
            except Account.DoesNotExist:
                 return Response({"error": "User has no account"}, status=status.HTTP_400_BAD_REQUEST)

            dto = DepositDTO(
                account_number=account.account_number,
                amount=serializer.validated_data['amount']
            )
            
            result = TransactionService.process_deposit(dto)
            if result.success:
                return Response(result.data.model_dump(), status=status.HTTP_200_OK)
            return Response({"errors": result.errors}, status=status.HTTP_400_BAD_REQUEST)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TransactionListView(APIView):
    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            account = request.user.account
        except Account.DoesNotExist:
            return Response({"error": "User has no account"}, status=status.HTTP_400_BAD_REQUEST)

        transactions = Transaction.objects.filter(
            Q(sender=account) | Q(receiver=account)
        ).order_by('-timestamp')
        
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)
