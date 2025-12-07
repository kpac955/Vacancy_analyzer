from typing import List

from .vacancy import Vacancy


def filter_vacancies(
    vacancies: List[Vacancy], filter_words: List[str]
) -> List[Vacancy]:
    """
    Фильтровать вакансии по ключевым словам
    """
    if not filter_words:
        return vacancies

    filtered = []
    for vacancy in vacancies:
        vacancy_text = f"{vacancy.description} {vacancy.title}".lower()
        if any(word.lower() in vacancy_text for word in filter_words if word.strip()):
            filtered.append(vacancy)

    return filtered


def get_vacancies_by_salary(
    vacancies: List[Vacancy], salary_range: str
) -> List[Vacancy]:
    """
    Фильтровать вакансии по диапазону зарплат
    """
    if not salary_range.strip():
        return vacancies

    try:
        if "-" in salary_range:
            min_salary, max_salary = map(int, salary_range.split("-"))
        else:
            min_salary = int(salary_range)
            max_salary = float("inf")
    except ValueError:
        print("Некорректный формат диапазона зарплат")
        return vacancies

    filtered = []
    for vacancy in vacancies:
        avg_salary = vacancy.get_average_salary()
        if min_salary <= avg_salary <= max_salary:
            filtered.append(vacancy)

    return filtered


def sort_vacancies(vacancies: List[Vacancy]) -> List[Vacancy]:
    """
    Сортировать вакансии по убыванию зарплаты
    """
    return sorted(vacancies, key=lambda v: v.get_average_salary(), reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], top_n: int) -> List[Vacancy]:
    """
    Получить топ N вакансий
    """
    return vacancies[:top_n]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """
    Вывести вакансии в читаемом формате
    """
    if not vacancies:
        print("Вакансии не найдены")
        return

    for i, vacancy in enumerate(vacancies, 1):
        print(f"\n{'=' * 60}")
        print(f"Вакансия #{i}")
        print(f"{'=' * 60}")
        print(vacancy)
        print(f"{'=' * 60}")
