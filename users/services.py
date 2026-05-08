from .repositories import UserRepository

class UserService:
    @staticmethod
    def deactivate_user(user):
        user.is_active = False
        user.save()

    @staticmethod
    def update_profile(user, data):
        return UserRepository.update_user(user, data)
