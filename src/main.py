from .hh_api import HeadHunterAPI
from .json_file_handler import JSONSaver
from .utils import (
    filter_vacancies,
    get_top_vacancies,
    get_vacancies_by_salary,
    print_vacancies,
    sort_vacancies,
)
from .vacancy import Vacancy


def user_interaction():
    """Функция для взаимодействия с пользователем"""
    # Создание экземпляра класса для работы с API сайтов с вакансиями
    hh_api = HeadHunterAPI()

    # Получение вакансий с hh.ru в формате JSON
    search_query = input("Введите поисковый запрос: ")
    hh_vacancies = hh_api.get_vacancies(search_query)

    # Преобразование набора данных из JSON в список объектов
    vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)

    # Пример работы конструктора класса с одной вакансией
    example_vacancy = Vacancy(
        "Python Developer",
        "https://hh.ru/vacancy/123456",
        "100 000-150 000 руб.",
        "Требования: опыт работы от 3 лет...",
    )

    # Сохранение информации о вакансиях в файл
    json_saver = JSONSaver()
    json_saver.add_vacancy(example_vacancy)

    # Получение параметров от пользователя
    top_n = int(input("Введите количество вакансий для вывода в топ N: "))
    filter_words = input("Введите ключевые слова для фильтрации вакансий: ").split()
    salary_range = input("Введите диапазон зарплат: ")  # Пример: 100000-150000

    # Фильтрация вакансий
    filtered_vacancies = filter_vacancies(vacancies_list, filter_words)

    # Фильтрация по зарплате
    ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)

    # Сортировка и получение топ N
    sorted_vacancies = sort_vacancies(ranged_vacancies)
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

    # Вывод результатов
    print_vacancies(top_vacancies)

    # Удаление вакансии
    json_saver.delete_vacancy(example_vacancy)


if __name__ == "__main__":
    user_interaction()
