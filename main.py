from data_service import add_new_project, get_all_projects
from exceptions import ProjectExistsError

def main():
    print("--- Тест 1: Добавление нового продукта ---")
    add_new_project("Чат-бот поддержки", "И.О. Волков", 300000)
    print("Успешно добавлен! Всего продуктов:", len(get_all_projects()))

    print("\n--- Тест 2: Попытка добавить дубликат ---")
    try:
        add_new_project("Мобильный банк", "Е.И. Кузнецова", 1200000)
    except ProjectExistsError as e:
        print(f"Перехвачена ошибка: {e}")

    print("\n--- Тест 3: Неверный формат бюджета ---")
    try:
        add_new_project("Новый портал", "А.В. Смирнов", "много денег")
    except ValueError as e:
        print(f"Перехвачена ошибка: {e}")

if __name__ == "__main__":
    main()
