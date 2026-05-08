from rest_framework.exceptions import APIException
from rest_framework import status

class TokenExpiredException(APIException):
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Срок действия токена истек. Войдите заново.'
    default_code = 'token_expired'

class InvalidTokenException(APIException):
    status_code = status.HTTP_401_UNAUTHORIZED
    default_detail = 'Невалидный токен доступа.'
    default_code = 'token_invalid'

class AccountDisabledException(APIException):
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = 'Ваш аккаунт заблокирован или удален.'
    default_code = 'account_disabled'
