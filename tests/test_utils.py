import os
import sys
import unittest

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from src.utils import (filter_vacancies, get_top_vacancies,  # noqa: E402
                       get_vacancies_by_salary, sort_vacancies)
from src.vacancy import Vacancy  # noqa: E402


class TestUtils(unittest.TestCase):
    def setUp(self):
        """Создаём тестовые вакансии"""
        self.vacancies = [
            Vacancy(
                "Python Developer",
                "http://hh.ru/vacancy1",
                {"from": 100000, "to": 150000, "currency": "RUR"},
                "Разработка на Python, Django, Flask",
            ),
            Vacancy(
                "Java Developer",
                "http://hh.ru/vacancy2",
                {"from": 120000, "to": 180000, "currency": "RUR"},
                "Разработка на Java, Spring",
            ),
            Vacancy(
                "Data Scientist",
                "http://hh.ru/vacancy3",
                {"from": 150000, "to": 200000, "currency": "RUR"},
                "Анализ данных, машинное обучение",
            ),
            Vacancy(
                "Стажёр Python",
                "http://hh.ru/vacancy4",
                {"from": 0, "to": 0, "currency": "не указана"},
                "Помощь в разработке",
            ),
        ]

    def test_filter_vacancies(self):
        """Фильтрация по ключевым словам"""
        filtered = filter_vacancies(self.vacancies, ["Python", "Django"])
        self.assertEqual(
            len(filtered), 2
        )  # Должны найти Python Developer и Стажёра Python

        filtered_none = filter_vacancies(self.vacancies, [])
        self.assertEqual(len(filtered_none), 4)

    def test_get_vacancies_by_salary(self):
        """Фильтрация по диапазону зарплат"""

        def test_get_vacancies_by_salary(self):
            """Фильтрация по диапазону зарплат"""
            ranged = get_vacancies_by_salary(self.vacancies, "130000-170000")
            self.assertEqual(len(ranged), 1)
            self.assertEqual(ranged[0].title, "Java Developer")

            ranged_all = get_vacancies_by_salary(self.vacancies, "0-1000000")
            self.assertEqual(len(ranged_all), 4)

            ranged_none = get_vacancies_by_salary(self.vacancies, "300000-400000")
            self.assertEqual(len(ranged_none), 0)

        ranged_empty = get_vacancies_by_salary(self.vacancies, "300000-400000")
        self.assertEqual(len(ranged_empty), 0)

    def test_sort_vacancies(self):
        """Сортировка по убыванию зарплаты"""
        sorted_list = sort_vacancies(self.vacancies)
        self.assertEqual(
            sorted_list[0].title, "Data Scientist"
        )  # Самая высокая зарплата
        self.assertEqual(sorted_list[-1].title, "Стажёр Python")  # Без зарплаты

    def test_get_top_vacancies(self):
        """Получение топ N вакансий"""
        top_2 = get_top_vacancies(self.vacancies, 2)
        self.assertEqual(len(top_2), 2)

        top_all = get_top_vacancies(self.vacancies, 10)
        self.assertEqual(len(top_all), 4)


if __name__ == "__main__":
    unittest.main()
