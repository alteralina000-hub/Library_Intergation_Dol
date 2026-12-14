# Модуль формирования отчетов по IT-проектам
from data_service import get_all_projects, get_project_by_id


def get_summary_report():
    """Формирует сводный отчет: общее количество IT-проектов и суммарный бюджет."""
    projects = get_all_projects()
    if not projects:
        return {"total_count": 0, "total_budget": 0}
    total_budget = sum(project.get("budget", 0) for project in projects)
    return {
        "total_count": len(projects),
        "total_budget": total_budget
    }


def format_project_card(project_id):
    """Возвращает отформатированную текстовую карточку IT-проекта по его ID."""
    if not isinstance(project_id, int):
        return "Ошибка: некорректный формат ID проекта."
    project = get_project_by_id(project_id)
    if not project:
        return f"Продукт с ID {project_id} не найден"
    return (
        f"Продукт №{project['id']}: {project['title']} | "
        f"Руководитель: {project['lead']} | Бюджет: {project['budget']} руб."
    )
def ask_user_for_project_id():
    """Запрашивает у пользователя ID IT-проекта с проверкой корректности ввода"""
    while True:
        print("Введите ID IT-проекта для поиска (только цифры):")
        user_input = input(">> ")
        try:
            project_id = int(user_input)
            return project_id
        except ValueError:
            print("ОШИБКА: Вы ввели не число. Попробуйте снова.")