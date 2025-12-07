from abc import ABC, abstractmethod
from typing import Any, Dict, List

import requests


class AbstractAPI(ABC):
    """Абстрактный класс для работы с API сервиса с вакансиями"""

    @abstractmethod
    def get_vacancies(self, search_query: str) -> List[Dict[str, Any]]:
        """
        Получить вакансии по поисковому запросу
        """
        pass

    def _connect_to_api(self, url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Подключение к API и получение данных
        """
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Ошибка подключения к API: {e}")
