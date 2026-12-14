import unittest
from unittest.mock import patch, mock_open
import data_service
from exceptions import ProjectExistsError


class TestCompanyModules(unittest.TestCase):
    """Набор модульных тестов для проекта 'Компания по разработке программных продуктов'"""

    def setUp(self):
        # Изолируем тесты: перед каждым тестом создаем чистую базу IT-проектов
        data_service.PROJECTS_DB.clear()
        data_service.PROJECTS_DB.extend([
            {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов", "budget": 500000},
            {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова", "budget": 1200000}
        ])

    def test_get_project_by_id_found(self):
        # 1. Позитивный тест: поиск существующего IT-проекта
        project = data_service.get_project_by_id(1)
        self.assertIsNotNone(project)
        self.assertEqual(project["title"], "CRM-система")

    def test_get_project_by_id_not_found(self):
        # 2. Негативный тест: поиск несуществующего ID (граничный случай)
        project = data_service.get_project_by_id(999)
        self.assertIsNone(project, "Должен вернуться None для несуществующего ID")

    def test_get_all_projects_empty(self):
        # 3. Граничный случай: база данных IT-проектов пуста
        data_service.PROJECTS_DB.clear()
        projects = data_service.get_all_projects()
        self.assertEqual(len(projects), 0)
        self.assertEqual(projects, [])

    @patch('builtins.open', new_callable=mock_open, read_data="1,CRM-система,А.В. Смирнов,500000\n")
    def test_load_projects_from_file(self, mock_file):
        # 4. Изолированный тест чтения файла без обращения к реальному диску
        result = data_service.load_projects_from_file("projects_db.txt")
        mock_file.assert_called_with("projects_db.txt", "r", encoding="utf-8")
        self.assertEqual(result, ["1,CRM-система,А.В. Смирнов,500000"])

    def test_add_new_project_valid(self):
        # 5. Позитивный тест: добавление нового IT-проекта
        new_project = data_service.add_new_project("Чат-бот поддержки", "И.О. Волков", 300000)
        self.assertIsNotNone(new_project)
        self.assertEqual(len(data_service.PROJECTS_DB), 3)

    def test_add_new_project_duplicate(self):
        # 6. Негативный тест: попытка добавить дубликат существующего проекта
        with self.assertRaises(ProjectExistsError):
            data_service.add_new_project("CRM-система", "А.В. Смирнов", 500000)


if __name__ == '__main__':
    unittest.main()


if __name__ == '__main__':
    unittest.main()