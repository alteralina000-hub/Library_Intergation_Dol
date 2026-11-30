from data_service import get_all_projects, get_project_by_id
def print_catalog():
    print("=== КАТАЛОГ ПРОГРАММНЫХ ПРОДУКТОВ ===")
    for p in get_all_projects():
        print(f"ID: {p['id']} | {p['title']} ({p['lead']})")
def print_project_card(project_id):
    p = get_project_by_id(project_id)
    if p:
        print(f"\n--- Карточка продукта №{project_id} ---\nНазвание: {p['title']}\nРуководитель: {p['lead']}")
    else:
        print(f"\nОшибка: Продукт с ID {project_id} не найден!")
def print_budget(projects):
    total = 0
    for p in projects:
        total += p.get("budget",0)
        print(f"общий бюджет: {total}")