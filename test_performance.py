import time
import timeit
import unittest
import data_service


class TestCompanyPerformance(unittest.TestCase):
    """Нагрузочное и профилировочное тестирование модуля data_service."""

    def setUp(self):
        """Подготовка чистой базы перед каждым замером."""
        data_service.PROJECTS_DB.clear()

    def test_bulk_insert_performance(self):
        """Проверка времени массового добавления 1000 IT-проектов."""
        count = 1000
        start_time = time.perf_counter()

        for i in range(1, count + 1):
            data_service.add_new_project(
                f"IT-проект №{i}",
                f"Руководитель {i}",
                100000 + i * 500
            )

        elapsed = time.perf_counter() - start_time
        throughput = count / elapsed
        print(f"\n[Нагрузка] Добавлено {count} проектов за {elapsed:.4f} сек ({throughput:.0f} оп/сек)")

        self.assertEqual(len(data_service.get_all_projects()), count)
        self.assertLess(elapsed, 2.0, "Превышен порог времени массового добавления (2.0 сек)")

    def test_search_latency_timeit(self):
        """Оценка среднего времени отклика поиска проекта по ID через timeit."""
        for i in range(1, 501):
            data_service.add_new_project(f"Система {i}", "И.И. Иванов", 250000)

        iterations = 1000
        total_time = timeit.timeit(
            stmt=lambda: data_service.get_project_by_id(499),
            number=iterations
        )
        avg_ms = (total_time / iterations) * 1000
        print(f"[Поиск] {iterations} запросов выполнены за {total_time:.4f} сек (средний отклик: {avg_ms:.4f} мс)")

        self.assertLess(total_time, 1.0, "Превышено допустимое время поиска")


if __name__ == '__main__':
    unittest.main()
# конец файла
#