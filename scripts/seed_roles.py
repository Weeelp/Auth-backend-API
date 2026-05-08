from permissions.models import Role

def run():
    roles = ['Admin', 'User', 'Manager', 'Guest']
    for role_name in roles:
        role, created = Role.objects.get_or_create(name=role_name)
        if created:
            print(f"Роль {role_name} создана")
        else:
            print(f"Роль {role_name} уже существует")

if __name__ == "__main__":
    run()
