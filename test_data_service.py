import unittest
from data_service import PROJECTS_DB, get_all_projects, get_project_by_id, add_new_project
from exceptions import ProjectExistsError

class TestDataService(unittest.TestCase):

    def setUp(self):
        PROJECTS_DB.clear()
        PROJECTS_DB.extend([
            {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов", "budget": 500000},
            {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова", "budget": 1200000},
            {"id": 3, "title": "Онлайн-платформа", "lead": "Д.С. Попов", "budget": 800000}
        ])

    def test_get_all_projects(self):
        result = get_all_projects()
        self.assertEqual(len(result), 3)

    def test_get_project_by_id_found(self):
        project = get_project_by_id(2)
        self.assertIsNotNone(project)
        self.assertEqual(project["title"], "Мобильный банк")

    def test_get_project_by_id_not_found(self):
        project = get_project_by_id(999)
        self.assertIsNone(project)

    def test_add_new_project_success(self):
        new_p = add_new_project("Чат-бот поддержки", "И.О. Волков", 300000)
        self.assertEqual(new_p["id"], 4)
        self.assertEqual(len(get_all_projects()), 4)

    def test_add_duplicate_project_raises_error(self):
        with self.assertRaises(ProjectExistsError):
            add_new_project("CRM-система", "А.В. Смирнов", 500000)

    def test_add_invalid_budget_raises_error(self):
        with self.assertRaises(ValueError):
            add_new_project("Новый портал", "Д.С. Попов", "не число")

if __name__ == "__main__":
    unittest.main()
