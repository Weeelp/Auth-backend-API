from .models import User

class UserRepository:
    @staticmethod
    def get_by_id(user_id):
        return User.objects.filter(id=user_id).first()

    @staticmethod
    def update_user(user, data):
        for attr, value in data.items():
            setattr(user, attr, value)
        user.save()
        return user
