import unittest
from data_service import PROJECTS_DB, add_new_project
from report_service import get_summary_report, format_project_card

class TestIntegration(unittest.TestCase):
    def setUp(self):
        PROJECTS_DB.clear()
        PROJECTS_DB.extend([
            {"id": 1, "title": "CRM-система", "lead": "А.В. Смирнов", "budget": 500000},
            {"id": 2, "title": "Мобильный банк", "lead": "Е.И. Кузнецова", "budget": 1200000}
        ])

    def test_summary_report_integration(self):
        report = get_summary_report()
        self.assertEqual(report["total_count"], 2)
        self.assertEqual(report["total_budget"], 1700000)

    def test_add_project_updates_report(self):
        add_new_project("Чат-бот поддержки", "И.О. Волков", 300000)
        report = get_summary_report()
        self.assertEqual(report["total_count"], 3)
        self.assertEqual(report["total_budget"], 2000000)

    def test_format_existing_project_card(self):
        card = format_project_card(1)
        self.assertIn("CRM-система", card)
        self.assertIn("А.В. Смирнов", card)

    def test_format_missing_project_card(self):
        card = format_project_card(999)
        self.assertEqual(card, "Продукт с ID 999 не найден")

if __name__ == "__main__":
    unittest.main()

