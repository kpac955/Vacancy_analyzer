import os
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from src.vacancy import Vacancy  # noqa: E402


class TestVacancy(unittest.TestCase):

    def setUp(self):
        self.sample_salary = {"from": 100000, "to": 150000, "currency": "RUR"}
        self.vacancy1 = Vacancy(
            "Python Developer",
            "https://hh.ru/vacancy/123",
            self.sample_salary,
            "Разработка backend приложений",
        )

        self.vacancy2 = Vacancy(
            "Senior Python Developer",
            "https://hh.ru/vacancy/124",
            {"from": 150000, "to": 200000, "currency": "RUR"},
            "Разработка высоконагруженных систем",
        )

    def test_vacancy_creation(self):
        self.assertEqual(self.vacancy1.title, "Python Developer")
        self.assertEqual(self.vacancy1.salary["from"], 100000)

    def test_salary_comparison(self):
        self.assertTrue(self.vacancy1 < self.vacancy2)
        self.assertTrue(self.vacancy2 > self.vacancy1)

    def test_average_salary(self):
        self.assertEqual(self.vacancy1.get_average_salary(), 125000)
        self.assertEqual(self.vacancy2.get_average_salary(), 175000)

    def test_validation_empty_title(self):
        with self.assertRaises(ValueError):
            Vacancy("", "https://hh.ru/vacancy/123", self.sample_salary, "desc")

    def test_str_method(self):
        """Проверка строкового представления"""
        result = str(self.vacancy1)
        self.assertIn("Python Developer", result)
        self.assertIn("100000 - 150000", result)
        self.assertIn("http", result)

    def test_validation_url(self):
        """Тест валидации данных"""
        with self.assertRaises(ValueError):
            Vacancy("", "http://hh.ru", {"from": 100}, "description")

        with self.assertRaises(ValueError):
            Vacancy("Title", "invalid_url", {"from": 100}, "description")

    def test_to_dict_from_dict(self):
        """Преобразование в словарь и обратно"""
        vacancy_dict = self.vacancy1.to_dict()
        new_vacancy = Vacancy.from_dict(vacancy_dict)

        self.assertEqual(self.vacancy1.title, new_vacancy.title)
        self.assertEqual(self.vacancy1.salary["from"], new_vacancy.salary["from"])


if __name__ == "__main__":
    unittest.main()
