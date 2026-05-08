from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import AccessRoleRule
from .serializers import AccessRoleRuleSerializer

class AdminRuleUpdateView(APIView):
    def patch(self, request, rule_id):
        try:
            rule = AccessRoleRule.objects.get(pk=rule_id)
            serializer = AccessRoleRuleSerializer(rule, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except AccessRoleRule.DoesNotExist:
            return Response({"error": "Правило не найдено"}, status=status.HTTP_404_NOT_FOUND)
