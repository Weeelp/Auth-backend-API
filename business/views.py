from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from permissions.models import AccessRoleRule
from permissions.services import PermissionService

class MySecretDataView(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            return Response({"data": "Это секретные данные для юзера " + request.user.email})
        return Response({"error": "401 Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

class GoodsActionView(APIView):
    """
    Универсальный контроллер для работы с товарами.
    Проверяет права динамически из БД.
    """
    def get(self, request):
        if not request.user.is_authenticated:
            return Response({"error": "401 Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)
        
        if not PermissionService.check_access(request.user, "Goods", "read"):
            return Response({"error": "403 Forbidden - Нет прав на чтение"}, status=status.HTTP_403_FORBIDDEN)
            
        return Response({"message": "Список товаров получен (MOCK DATA)"})

    def delete(self, request):
        if not request.user.is_authenticated:
            return Response({"error": "401 Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

        if not PermissionService.check_access(request.user, "Goods", "delete"):
            return Response({"error": "403 Forbidden - Нет прав на удаление"}, status=status.HTTP_403_FORBIDDEN)

        return Response({"message": "Объект Goods успешно удален!"})
