class LibraryError(Exception):
    """Базовый класс для всех ошибок библиотеки"""
    pass
class BoookAlreadyExistsError(LibraryError)
        """Ошибка: книга уже есть в базе"""
        def _init(self, title):
            self.title = title
            self.message = f"Книга с названием '{title}' уже существвует в каталоге"
            super()._init_(self.messag)
class BookNotFoundError(LibraryError):
    """Ошибка: Книга не найдена"""
    pass