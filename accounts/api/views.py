from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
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

class LoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data,
                                           context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.id,
            'email': user.email,
            'username': user.username
        })
