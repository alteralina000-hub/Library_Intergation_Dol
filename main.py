# Главный файл (Интеграция)
from report_service import print_catalog, print_book_card

def main():
    print("Библиотека запущена.")
    print_catalog()
            
    print("\nЗапрос карточки книги...")
    print_book_card(2)
                        
    print("\nЗапрос несуществующей книги...")
    print_book_card(99)

if __name__ == "__main__":
    main()
