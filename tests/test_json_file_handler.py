import json
import os
import tempfile
from unittest.mock import patch

from src.json_file_handler import JSONSaver
from src.vacancy import Vacancy


def test_ensure_file_exists_creates_file():
    """Тест на создание файла при его отсутствии"""
    with tempfile.TemporaryDirectory() as tmpdir:
        filename = os.path.join(tmpdir, "test_vacancies.json")

        # Убедимся, что файл не существует
        assert not os.path.exists(filename)

        # Создаем объект
        JSONSaver(filename)
        assert os.path.exists(filename)

        # Проверяем, что файл содержит пустой список
        with open(filename, "r", encoding="utf-8") as f:
            content = json.load(f)
        assert content == []


def test_read_vacancies_empty_file():
    """Тест чтения из пустого файла"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("[]")
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)
        vacancies = saver._read_vacancies()
        assert vacancies == []
    finally:
        os.unlink(temp_file)


def test_read_vacancies_invalid_json():
    """Тест чтения из файла с невалидным JSON"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("invalid json")
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)
        vacancies = saver._read_vacancies()
        assert vacancies == []
    finally:
        os.unlink(temp_file)


def test_write_vacancies():
    """Тест записи вакансий в файл"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)
        test_data = [{"id": 1, "title": "Test"}]

        saver._write_vacancies(test_data)

        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)

        assert content == test_data
    finally:
        os.unlink(temp_file)


def test_is_duplicate():
    """Тест проверки дубликатов"""
    saver = JSONSaver("test.json")

    # Создаем тестовые данные
    vacancy1 = Vacancy(
        "Python Developer", "http://example.com/1", "100000", "Description"
    )
    vacancy2 = Vacancy(
        "Python Developer", "http://example.com/1", "120000", "Description"
    )
    vacancy3 = Vacancy(
        "Python Developer", "http://example.com/2", "100000", "Description"
    )

    existing_vacancies = [vacancy1.to_dict()]

    assert saver._is_duplicate(vacancy1, existing_vacancies) is True
    assert saver._is_duplicate(vacancy2, existing_vacancies) is True
    assert saver._is_duplicate(vacancy3, existing_vacancies) is False


def test_add_vacancy():
    """Тест добавления вакансии"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)
        vacancy = Vacancy(
            "Python Developer", "http://example.com", "100000-150000", "Test"
        )

        # Первое добавление
        saver.add_vacancy(vacancy)

        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)

        assert len(content) == 1
        assert content[0]["title"] == "Python Developer"

        # Попытка добавить дубликат
        saver.add_vacancy(vacancy)

        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)

        assert len(content) == 1
    finally:
        os.unlink(temp_file)


def test_get_vacancies_no_criteria():
    """Тест получения всех вакансий без критериев"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(
            [
                {
                    "title": "Python Developer",
                    "url": "http://example.com/1",
                    "salary": "100000",
                    "description": "Test 1",
                },
                {
                    "title": "Java Developer",
                    "url": "http://example.com/2",
                    "salary": "120000",
                    "description": "Test 2",
                },
            ],
            f,
        )
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)
        vacancies = saver.get_vacancies()

        assert len(vacancies) == 2
        assert isinstance(vacancies[0], Vacancy)
        assert vacancies[0].title == "Python Developer"
        assert vacancies[1].title == "Java Developer"
    finally:
        os.unlink(temp_file)


def test_get_vacancies_with_keywords():
    """Тест фильтрации по ключевым словам"""
    test_data = [
        {
            "title": "Python Developer",
            "url": "http://example.com/1",
            "salary": "100000 руб.",
            "description": "Need Python and Django experience",
        },
        {
            "title": "Java Developer",
            "url": "http://example.com/2",
            "salary": "120000 руб.",
            "description": "Java Spring experience required",
        },
        {
            "title": "Web Developer",
            "url": "http://example.com/3",
            "salary": "90000 руб.",
            "description": "HTML CSS JS",
        },
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Поиск по Python
        vacancies = saver.get_vacancies({"keywords": ["python"]})
        assert len(vacancies) == 1
        assert vacancies[0].title == "Python Developer"

        # Поиск по Java
        vacancies = saver.get_vacancies({"keywords": ["Java"]})
        assert len(vacancies) == 1
        assert vacancies[0].title == "Java Developer"

        # Поиск по Spring
        vacancies = saver.get_vacancies({"keywords": ["spring"]})
        assert len(vacancies) == 1
        assert vacancies[0].title == "Java Developer"

        # Несколько ключевых слов
        vacancies = saver.get_vacancies({"keywords": ["python", "django"]})
        assert len(vacancies) == 1

        # Ключевое слово, которого нет
        vacancies = saver.get_vacancies({"keywords": ["ruby"]})
        assert len(vacancies) == 0

        # Пустой список ключевых слов
        vacancies = saver.get_vacancies({"keywords": []})
        assert len(vacancies) == 3
    finally:
        os.unlink(temp_file)


def test_get_vacancies_with_min_salary():
    """Тест фильтрации по минимальной зарплате"""
    test_data = [
        {
            "title": "Junior",
            "url": "http://example.com/1",
            "salary": "50000 руб.",
            "description": "Junior position",
        },
        {
            "title": "Middle",
            "url": "http://example.com/2",
            "salary": "100000 руб.",
            "description": "Middle position",
        },
        {
            "title": "Senior",
            "url": "http://example.com/3",
            "salary": "150000 руб.",
            "description": "Senior position",
        },
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Фильтр по минимальной зарплате 80000
        vacancies = saver.get_vacancies({"min_salary": 80000})
        # Должно найти Middle (100000) и Senior (150000)
        assert len(vacancies) == 2

        # Проверяем, что Junior не попал
        titles = [v.title for v in vacancies]
        assert "Junior" not in titles
        assert "Middle" in titles
        assert "Senior" in titles

        # Фильтр по минимальной зарплате 200000
        vacancies = saver.get_vacancies({"min_salary": 200000})
        assert len(vacancies) == 0

        # Без фильтра по зарплате
        vacancies = saver.get_vacancies({})
        assert len(vacancies) == 3

        # С min_salary = None
        vacancies = saver.get_vacancies({"min_salary": None})
        assert len(vacancies) == 3
    finally:
        os.unlink(temp_file)


def test_get_vacancies_combined_criteria():
    """Тест комбинированных критериев"""
    test_data = [
        {
            "title": "Python Developer",
            "url": "http://example.com/1",
            "salary": "80000 руб.",
            "description": "Python Django Flask",
        },
        {
            "title": "Python Senior",
            "url": "http://example.com/2",
            "salary": "150000 руб.",
            "description": "Senior Python Developer",
        },
        {
            "title": "Java Developer",
            "url": "http://example.com/3",
            "salary": "120000 руб.",
            "description": "Java Spring",
        },
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Python с зарплатой от 100000
        vacancies = saver.get_vacancies({"keywords": ["python"], "min_salary": 100000})
        # Должен найти только Python Senior (150000)
        assert len(vacancies) == 1
        assert vacancies[0].title == "Python Senior"

        # Python без фильтра по зарплате
        vacancies = saver.get_vacancies({"keywords": ["python"]})
        assert len(vacancies) == 2

        # Без ключевых слов, только зарплата
        vacancies = saver.get_vacancies({"min_salary": 120000})
        assert len(vacancies) == 2
    finally:
        os.unlink(temp_file)


def test_delete_vacancy():
    """Тест удаления вакансии"""
    test_data = [
        {
            "title": "Python Developer",
            "url": "http://example.com/1",
            "salary": "100000 руб.",
            "description": "Test 1",
        },
        {
            "title": "Java Developer",
            "url": "http://example.com/2",
            "salary": "120000 руб.",
            "description": "Test 2",
        },
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Создаем объект вакансии для удаления
        vacancy_to_delete = Vacancy.from_dict(test_data[0])

        # Удаляем вакансию
        saver.delete_vacancy(vacancy_to_delete)

        # Проверяем, что осталась только одна вакансия
        vacancies = saver.get_vacancies()
        assert len(vacancies) == 1
        assert vacancies[0].title == "Java Developer"

        # Пытаемся удалить несуществующую вакансию
        saver.delete_vacancy(vacancy_to_delete)
        vacancies = saver.get_vacancies()
        assert len(vacancies) == 1
    finally:
        os.unlink(temp_file)


def test_clear_file():
    """Тест очистки файла"""
    test_data = [
        {
            "title": "Python Developer",
            "url": "http://example.com/1",
            "salary": "100000 руб.",
            "description": "Test",
        }
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        json.dump(test_data, f)
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Проверяем, что файл не пустой
        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)
        assert len(content) == 1

        # Очищаем файл
        saver.clear_file()

        # Проверяем, что файл пуст
        with open(temp_file, "r", encoding="utf-8") as f:
            content = json.load(f)
        assert content == []
    finally:
        os.unlink(temp_file)


def test_vacancy_conversion():
    """Тест конвертации вакансий"""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        temp_file = f.name

    try:
        saver = JSONSaver(temp_file)

        # Создаем вакансию с правильными аргументами
        original_vacancy = Vacancy(
            title="Test Developer",
            url="http://test.com",
            salary="100000-150000 руб.",
            description="Test description with keywords",
        )

        # Добавляем вакансию
        saver.add_vacancy(original_vacancy)

        # Получаем вакансии обратно
        vacancies = saver.get_vacancies()

        assert len(vacancies) == 1
        restored_vacancy = vacancies[0]

        # Проверяем, что данные сохранились
        assert restored_vacancy.title == original_vacancy.title
        assert restored_vacancy.url == original_vacancy.url
        assert restored_vacancy.description == original_vacancy.description
    finally:
        os.unlink(temp_file)


def test_read_vacancies_file_not_found():
    """Тест чтения при отсутствии файла"""
    with tempfile.TemporaryDirectory() as tmpdir:
        non_existent_file = os.path.join(tmpdir, "nonexistent.json")

        with patch("os.path.exists", return_value=False):
            saver = JSONSaver(non_existent_file)
            vacancies = saver._read_vacancies()
            assert vacancies == []
