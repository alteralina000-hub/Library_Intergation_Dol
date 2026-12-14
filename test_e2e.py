import unittest
import data_service


class TestEndToEndCompany(unittest.TestCase):
    """Сквозной тест (E2E): полный цикл работы с IT-проектом"""

    def setUp(self):
        # Начинаем сценарий с чистой базы проектов
        data_service.PROJECTS_DB.clear()

    def test_full_project_workflow(self):
        """Сценарий: добавление IT-проекта, проверка каталога, поиск и негативный ввод"""
        print("\n--- Начало E2E теста ---")

        # Шаг 1: Добавление нового IT-проекта
        print("Шаг 1: Добавление IT-проекта 'Платформа аналитики'")
        new_project = data_service.add_new_project("Платформа аналитики", "Д.С. Орлов", 850000)
        self.assertIsNotNone(new_project, "Проект должен быть создан")

        # Шаг 2: Проверка общего каталога проектов
        print("Шаг 2: Проверка каталога IT-проектов")
        catalog = data_service.get_all_projects()
        self.assertEqual(len(catalog), 1, "В каталоге должен быть 1 проект")

        # Шаг 3: Поиск созданного проекта по его ID
        project_id = catalog[0]["id"]
        print(f"Шаг 3: Поиск проекта по ID {project_id}")
        found_project = data_service.get_project_by_id(project_id)
        self.assertEqual(found_project["title"], "Платформа аналитики")

        # Шаг 4: Негативный сценарий (попытка добавить проект с пустым названием)
        print("Шаг 4: Попытка добавить проект без названия")
        with self.assertRaises(ValueError):
            data_service.add_new_project("", "И.О. Волков", 200000)

        print("--- E2E тест успешно завершен ---")


if __name__ == '__main__':
    unittest.main()