from typing import Any, Dict, List


from .abstract_api import AbstractAPI


class HeadHunterAPI(AbstractAPI):
    """Класс для работы с API HeadHunter"""

    def __init__(self):
        self._base_url = "https://api.hh.ru/vacancies"

    def get_vacancies(self, search_query: str) -> List[Dict[str, Any]]:
        """
        Получить вакансии с hh.ru по поисковому запросу
        """
        params = {
            "text": search_query,
            "per_page": 100,
            "area": 113,  # Россия
            "only_with_salary": False,
        }

        data = self._connect_to_api(self._base_url, params)
        return data.get("items", [])
