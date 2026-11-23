# Модуль данных (API)
BOOKS_DB = [
    {"id": 1, "title": "Война и мир", "author": "Л.Н. Толстой"},
        {"id": 2, "title": "Преступление и наказание", "author": "Ф.М. Достоевский"},
            {"id": 3, "title": "Мастер и Маргарита", "author": "М.А. Булгаков"}
            ]

def get_all_books():
    """Возвращает список всех книг"""
    return BOOKS_DB

def get_book_by_id(book_id):
    """Возвращает книгу по ID"""
    for book in BOOKS_DB:
        if book["id"] == book_id:
            return book
    return None
