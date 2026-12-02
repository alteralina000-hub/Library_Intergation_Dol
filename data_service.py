import logging
from exceptions import ProjectExistsError

logging.basicConfig(
    filename='company.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

PROJECTS_DB = [
    {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов", "budget": 500000},
    {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова", "budget": 1200000},
    {"id": 3, "title": "Онлайн-платформа", "lead": "Д.С. Попов", "budget": 800000}
]

def get_all_projects():
    return PROJECTS_DB

def get_project_by_id(project_id):
    for p in PROJECTS_DB:
        if p["id"] == project_id:
            return p
    return None

def add_new_project(title, lead, budget):
    for p in PROJECTS_DB:
        if p["title"].lower() == title.lower():
            logging.error(f"Попытка дублирования продукта: {title}")
            raise ProjectExistsError(title)
    try:
        budget = int(budget)
    except ValueError:
        logging.error(f"Некорректный бюджет '{budget}' для продукта '{title}'")
        raise ValueError("Бюджет должен быть целым числом!")

    new_p = {"id": len(PROJECTS_DB) + 1, "title": title, "lead": lead, "budget": budget}
    PROJECTS_DB.append(new_p)
    return new_p
