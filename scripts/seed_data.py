from permissions.models import Role, BusinessElement, AccessRoleRule
from users.models import User

admin_role, _ = Role.objects.get_or_create(name="Admin")
user_role, _ = Role.objects.get_or_create(name="User")

goods, _ = BusinessElement.objects.get_or_create(name="Goods")

AccessRoleRule.objects.get_or_create(role=admin_role, element=goods, read_permission=True, delete_permission=True)
AccessRoleRule.objects.get_or_create(role=user_role, element=goods, read_permission=True, delete_permission=False)

me = User.objects.get(email="test@example.com")
me.role = admin_role
me.save()
