from .models import Role, AccessRoleRule, BusinessElement

class PermissionRepository:
    @staticmethod
    def get_role_by_name(name):
        return Role.objects.filter(name=name).first()

    @staticmethod
    def get_rule(role, element_name):
        return AccessRoleRule.objects.filter(
            role=role, 
            element__name=element_name
        ).first()

    @staticmethod
    def get_all_roles():
        return Role.objects.all()
