import os
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.hh_api import HeadHunterAPI  # noqa: E402


class TestHeadHunterAPI(unittest.TestCase):
    @patch("requests.get")
    def test_get_vacancies_success(self, mock_get):
        """Успешный запрос к API"""
        mock_response = Mock()
        mock_response.json.return_value = {
            "items": [
                {
                    "name": "Python Developer",
                    "alternate_url": "http://hh.ru/vacancy123",
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"responsibility": "Разработка"},
                }
            ]
        }
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        self.assertEqual(len(vacancies), 1)
        self.assertEqual(vacancies[0]["name"], "Python Developer")
        mock_get.assert_called_once()

    @patch("requests.get")
    def test_get_vacancies_empty(self, mock_get):
        """Пустой ответ от API"""
        mock_response = Mock()
        mock_response.json.return_value = {"items": []}
        mock_response.raise_for_status = Mock()
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("NonExistentQuery")

        self.assertEqual(len(vacancies), 0)


if __name__ == "__main__":
    unittest.main()
