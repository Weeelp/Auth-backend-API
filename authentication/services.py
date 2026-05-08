from .jwt_services import JWTService
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed

class AuthService:
    @staticmethod
    def login_user(email, password):
        user = authenticate(email=email, password=password)
        
        if not user:
            raise AuthenticationFailed("Неверный email или пароль")
        
        if not user.is_active:
            raise AuthenticationFailed("Аккаунт деактивирован")

        token = JWTService.create_token(user.id)
        return user, token
