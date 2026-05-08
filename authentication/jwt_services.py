import jwt
from datetime import timedelta
from django.conf import settings
from django.utils import timezone
class JWTService:
    @staticmethod
    def create_token(user_id):
        now = timezone.now()
        payload = {
            'user_id': user_id,
            'exp': now + timedelta(days=1),
            'iat': now,
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm='HS256')

    @staticmethod
    def decode_token(token):
        try:
            return jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return None
