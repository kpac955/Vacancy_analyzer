import json
import os
from typing import Any, Dict, List

from .abstract_file_handler import AbstractFileHandler
from .vacancy import Vacancy


class JSONSaver(AbstractFileHandler):
    """Класс для сохранения вакансий в JSON-файл"""

    def __init__(self, filename: str = "vacancies.json"):
        self._filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Убедиться, что файл существует"""
        if not os.path.exists(self._filename):
            with open(self._filename, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _read_vacancies(self) -> List[Dict[str, Any]]:
        """Прочитать вакансии из файла"""
        try:
            with open(self._filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_vacancies(self, vacancies: List[Dict[str, Any]]) -> None:
        """Записать вакансии в файл"""
        with open(self._filename, "w", encoding="utf-8") as f:
            json.dump(vacancies, f, ensure_ascii=False, indent=2)

    def _is_duplicate(
        self, new_vacancy: Vacancy, existing_vacancies: List[Dict[str, Any]]
    ) -> bool:
        """Проверить, является ли вакансия дубликатом"""
        new_dict = new_vacancy.to_dict()
        for existing in existing_vacancies:
            if (
                existing["title"] == new_dict["title"]
                and existing["url"] == new_dict["url"]
            ):
                return True
        return False

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавить вакансию в JSON-файл"""
        vacancies_data = self._read_vacancies()
        vacancy_dict = vacancy.to_dict()

        if not self._is_duplicate(vacancy, vacancies_data):
            vacancies_data.append(vacancy_dict)
            self._write_vacancies(vacancies_data)

    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Vacancy]:
        """
        Получить вакансии из JSON-файла по критериям
        """
        vacancies_data = self._read_vacancies()
        vacancies = [Vacancy.from_dict(data) for data in vacancies_data]

        if not criteria:
            return vacancies

        filtered_vacancies = []
        for vacancy in vacancies:
            matches = True

            if "keywords" in criteria and criteria["keywords"]:
                keyword_match = any(
                    keyword.lower() in vacancy.description.lower()
                    or keyword.lower() in vacancy.title.lower()
                    for keyword in criteria["keywords"]
                )
                if not keyword_match:
                    matches = False

            if "min_salary" in criteria and criteria["min_salary"] is not None:
                if vacancy.get_average_salary() < criteria["min_salary"]:
                    matches = False

            if matches:
                filtered_vacancies.append(vacancy)

        return filtered_vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удалить вакансию из JSON-файла"""
        vacancies_data = self._read_vacancies()
        vacancy_dict = vacancy.to_dict()

        vacancies_data = [
            v
            for v in vacancies_data
            if not (
                v["title"] == vacancy_dict["title"] and v["url"] == vacancy_dict["url"]
            )
        ]

        self._write_vacancies(vacancies_data)

    def clear_file(self) -> None:
        """Очистить JSON-файл"""
        self._write_vacancies([])
