from .models import AccessRoleRule

class PermissionService:
    @staticmethod
    def check_access(user, element_name, action):
        if not user.is_authenticated or not user.role:
            return False
            
        try:
            rule = AccessRoleRule.objects.get(role=user.role, element__name=element_name)
            return getattr(rule, f"{action}_permission", False)
        except AccessRoleRule.DoesNotExist:
            return False
