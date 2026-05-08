from permissions.models import Role, BusinessElement, AccessRoleRule

def run():
    elements = ['Goods', 'Orders', 'Users', 'Reports']
    for el_name in elements:
        BusinessElement.objects.get_or_create(name=el_name)

    admin_role = Role.objects.get(name='Admin')
    user_role = Role.objects.get(name='User')
    goods = BusinessElement.objects.get(name='Goods')

    AccessRoleRule.objects.get_or_create(
        role=admin_role, 
        element=goods,
        read_permission=True,
        read_all_permission=True,
        create_permission=True,
        update_permission=True,
        update_all_permission=True,
        delete_permission=True,
        delete_all_permission=True
    )

    AccessRoleRule.objects.get_or_create(
        role=user_role, 
        element=goods,
        read_permission=True,
        create_permission=True
    )
    print("Права доступа успешно настроены")

if __name__ == "__main__":
    run()
