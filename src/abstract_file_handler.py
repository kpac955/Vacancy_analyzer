from abc import ABC, abstractmethod
from typing import Any, Dict, List

from .vacancy import Vacancy


class AbstractFileHandler(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавить вакансию в файл"""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Vacancy]:
        """Получить вакансии из файла по критериям"""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удалить вакансию из файла"""
        pass

    @abstractmethod
    def clear_file(self) -> None:
        """Очистить файл"""
        pass
