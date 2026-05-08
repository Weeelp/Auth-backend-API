from users.models import User
from permissions.models import Role

def run():
    admin_role, _ = Role.objects.get_or_create(name="Admin")
    User.objects.create_superuser(
        email="admin@admin.com",
        password="adminpassword",
        first_name="Главный",
        last_name="Админ",
        role=admin_role
    )
