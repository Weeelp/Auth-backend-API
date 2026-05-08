from rest_framework.exceptions import APIException

class AccessDeniedException(APIException):
    status_code = 403
    default_detail = 'У вашей роли недостаточно прав.'
    default_code = 'access_denied'
