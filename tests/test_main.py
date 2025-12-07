import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


class TestMain(unittest.TestCase):
    def test_import_main(self):
        """Просто проверяем, что модуль main импортируется и содержит функцию"""
        try:
            from src.main import user_interaction

            self.assertTrue(callable(user_interaction))
            print("✓ Модуль main успешно импортирован")
        except ImportError as e:
            self.fail(f"Не удалось импортировать main: {e}")

    def test_main_structure(self):
        """Проверяем, что в main есть необходимая структура"""
        from src.main import user_interaction

        # Проверяем, что функция имеет docstring
        self.assertIsNotNone(user_interaction.__doc__)
        self.assertIn("взаимодействия", user_interaction.__doc__.lower())


if __name__ == "__main__":
    unittest.main()
