from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import AccountCreateSerializer
from accounts.services import AccountService
from accounts.dtos import AccountCreateDTO

class AccountCreateView(APIView):
    def post(self, request):
        serializer = AccountCreateSerializer(data=request.data)
        if serializer.is_valid():
            dto = AccountCreateDTO(**serializer.validated_data)
            result = AccountService.create_account(dto)
            
            if result.success:
                return Response(result.data.model_dump(), status=status.HTTP_201_CREATED)
            return Response({"errors": result.errors}, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AccountDetailView(APIView):
    def get(self, request):
        # Assuming authenticated user
        if not request.user.is_authenticated:
            return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
            
        result = AccountService.get_account_by_user(request.user.id)
        if result.success:
             return Response(result.data.model_dump())
        return Response({"errors": result.errors}, status=status.HTTP_404_NOT_FOUND)
