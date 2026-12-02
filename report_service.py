from data_service import get_all_projects, get_project_by_id

def get_summary_report():
    projects = get_all_projects()
    total_count = len(projects)
    total_budget = sum(p.get("budget", 0) for p in projects)
    return {
        "total_count": total_count,
        "total_budget": total_budget
    }

def format_project_card(project_id):
    project = get_project_by_id(project_id)
    if not project:
        return f"Продукт с ID {project_id} не найден"
    return f"Продукт: {project['title']} | Руководитель: {project['lead']} | Бюджет: {project.get('budget', 0)}"
