class CompanyError(Exception):
    """Базовое исключение для информационной системы компании"""
    pass

class ProjectExistsError(CompanyError):
    """Ошибка: программный продукт уже существует в базе"""
    def __init__(self, title):
        self.message = f"Продукт '{title}' уже зарегистрирован в системе!"
        super().__init__(self.message)
