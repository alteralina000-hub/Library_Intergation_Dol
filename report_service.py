# Модуль отчетов (Интеграция)
from data_service import get_all_books, get_book_by_id

def print_catalog():
    print("=== КАТАЛОГ КНИГ ===")
    books = get_all_books()
    if not books:
        print("Каталог пуст.")
        return
    for book in books:
        print(f"ID: {book['id']} | {book['title']} ({book['author']})")

def print_book_card(book_id):
    book = get_book_by_id(book_id)
    if book:
        print(f"\n--- Карточка книги №{book_id} ---")
        print(f"Название: {book['title']}")
        print(f"Автор: {book['author']}")
    else:
        print(f"\nОшибка: Книга с ID {book_id} не найдена!")
