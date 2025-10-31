#Валидатор для username и password
class Validator:
    @staticmethod
    def validate_username(username: str) -> bool:
        if len(username.strip()) <= 10:
            return True
        return False

    @staticmethod
    def validate_password(password: str) -> bool:
        if len(password.strip()) <= 25:
            return True
        return False

