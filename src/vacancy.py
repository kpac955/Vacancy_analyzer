import re
from typing import Any, Dict, List


class Vacancy:
    """Класс для представления вакансии"""

    __slots__ = ["_title", "_url", "_salary", "_description"]

    def __init__(self, title: str, url: str, salary: Dict[str, Any], description: str):
        """
        Инициализация вакансии
        """
        self._title = self._validate_title(title)
        self._url = self._validate_url(url)
        self._salary = self._validate_salary(salary)
        self._description = self._validate_description(description)

    def _validate_title(self, title: str) -> str:
        """Валидация названия вакансии"""
        if not title or not isinstance(title, str):
            raise ValueError("Название вакансии должно быть непустой строкой")
        return title.strip()

    def _validate_url(self, url: str) -> str:
        """Валидация URL вакансии"""
        if not url or not isinstance(url, str):
            raise ValueError("URL вакансии должен быть непустой строкой")
        url_pattern = re.compile(r"^https?://\S+")
        if not url_pattern.match(url):
            raise ValueError("Некорректный URL вакансии")
        return url

    def _validate_salary(self, salary: Dict[str, Any]) -> Dict[str, Any]:
        """Валидация зарплаты"""
        if salary is None:
            return {"from": 0, "to": 0, "currency": "не указана"}

        if isinstance(salary, str):
            return self._parse_salary_string(salary)

        if not isinstance(salary, dict):
            raise ValueError("Зарплата должна быть словарем или None")

        validated_salary = {
            "from": salary.get("from", 0) or 0,
            "to": salary.get("to", 0) or 0,
            "currency": salary.get("currency", "RUR") or "RUR",
        }

        return validated_salary

    def _parse_salary_string(self, salary_str: str) -> Dict[str, Any]:
        """Парсинг строки зарплаты как в примере задания"""
        try:
            if "руб" in salary_str.lower():
                numbers = salary_str.replace("руб.", "").replace(" ", "").strip()
                if "-" in numbers:
                    salary_from, salary_to = map(int, numbers.split("-"))
                    return {"from": salary_from, "to": salary_to, "currency": "RUR"}
                else:
                    return {"from": int(numbers), "to": int(numbers), "currency": "RUR"}
            return {"from": 0, "to": 0, "currency": "не указана"}
        except (ValueError, AttributeError):
            return {"from": 0, "to": 0, "currency": "не указана"}

    def _validate_description(self, description: str) -> str:
        """Валидация описания"""
        if not description or not isinstance(description, str):
            return "Описание не указано"
        return description.strip()

    @property
    def title(self) -> str:
        return self._title

    @property
    def url(self) -> str:
        return self._url

    @property
    def salary(self) -> Dict[str, Any]:
        return self._salary

    @property
    def description(self) -> str:
        return self._description

    def get_average_salary(self) -> int:
        """Получить среднюю зарплату"""
        salary_from = self._salary["from"]
        salary_to = self._salary["to"]

        if salary_from and salary_to:
            return (salary_from + salary_to) // 2
        elif salary_from:
            return salary_from
        elif salary_to:
            return salary_to
        else:
            return 0

    # Методы сравнения по зарплате
    def __eq__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.get_average_salary() == other.get_average_salary()

    def __lt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.get_average_salary() < other.get_average_salary()

    def __le__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.get_average_salary() <= other.get_average_salary()

    def __gt__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.get_average_salary() > other.get_average_salary()

    def __ge__(self, other) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.get_average_salary() >= other.get_average_salary()

    def __str__(self) -> str:
        salary_info = ""
        if self._salary["from"] or self._salary["to"]:
            if self._salary["from"] and self._salary["to"]:
                salary_info = f"{self._salary['from']} - {self._salary['to']} {self._salary['currency']}"
            elif self._salary["from"]:
                salary_info = f"от {self._salary['from']} {self._salary['currency']}"
            elif self._salary["to"]:
                salary_info = f"до {self._salary['to']} {self._salary['currency']}"
        else:
            salary_info = "Зарплата не указана"

        return (
            f"Вакансия: {self._title}\n"
            f"Зарплата: {salary_info}\n"
            f"Ссылка: {self._url}\n"
            f"Описание: {self._description[:100]}..."
        )

    def to_dict(self) -> Dict[str, Any]:
        """Преобразовать вакансию в словарь"""
        return {
            "title": self._title,
            "url": self._url,
            "salary": self._salary,
            "description": self._description,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Vacancy":
        """Создать вакансию из словаря"""
        return cls(
            title=data["title"],
            url=data["url"],
            salary=data["salary"],
            description=data["description"],
        )

    @staticmethod
    def cast_to_object_list(vacancies_data: List[Dict[str, Any]]) -> List["Vacancy"]:
        """
        Преобразовать список словарей с данными о вакансиях в список объектов Vacancy
        """
        vacancies = []
        for vacancy_data in vacancies_data:
            try:
                salary = vacancy_data.get("salary")
                if salary:
                    salary = {
                        "from": salary.get("from"),
                        "to": salary.get("to"),
                        "currency": salary.get("currency", "RUR"),
                    }

                description = (
                    vacancy_data.get("snippet", {}).get("responsibility", "")
                    or "Описание не указано"
                )

                vacancy = Vacancy(
                    title=vacancy_data.get("name", ""),
                    url=vacancy_data.get("alternate_url", ""),
                    salary=salary,
                    description=description,
                )
                vacancies.append(vacancy)
            except (ValueError, KeyError) as e:
                print(f"Ошибка при создании вакансии: {e}")
                continue

        return vacancies
