PROJECTS_DB = [
    {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов"},
    {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова"},
    {"id": 3, "title": "Онлайн-платформа", "lead": "Д.С. Попов"}
]
def get_all_projects():
    return PROJECTS_DB
def get_project_by_id(project_id):
    for p in PROJECTS_DB:
        if p["id"] == project_id:
            return p
    return None
def get_project_by_index(index):
    try:
        return PROJECTS_DB[index]
    except IndexError:
        return None    