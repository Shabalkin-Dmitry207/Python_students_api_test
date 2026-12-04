# Students API Test Framework

Автотесты для проверки CRUD-операций сервиса управления студентами.

Документация API: http://194.87.126.16/apidocs

## Используемые инструменты

- Python
- Pytest
- Requests
- Faker
- Allure

## Требования

- Python 3.14+
- Node.js и npm для генерации отчётов Allure 3
- Make (опционально)

## Установка

Клонировать репозиторий:

```bash
git clone https://github.com/Shabalkin-Dmitry207/Python_students_api_test.git
cd Python_students_api_test
```

Создать виртуальное окружение:

```bash
python -m venv .venv
```

Активировать окружение (Windows CMD):

```cmd
.venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Запуск тестов

Запуск всех тестов:

```bash
python -m pytest
```

Запуск позитивных тестов:

```bash
python -m pytest tests/test_students.py
```

Запуск негативных тестов:

```bash
python -m pytest tests/test_students_negative.py
```

## Формирование отчёта Allure

```bash
npx allure@3 generate allure-results
npx allure@3 open allure-report
```

## Запуск через Makefile

| Команда | Описание |
|---|---|
| `make test` | Запуск тестов |
| `make clean` | Очистка предыдущих результатов |
| `make report` | Генерация и открытие отчёта |
| `make all` | Очистка, запуск тестов и формирование отчёта |

## Структура проекта

- `api/` — клиент для работы с API.
- `config/` — настройки тестового окружения.
- `tests/` — позитивные и негативные тесты.
- `utils/` — генератор тестовых данных.
- `doc/` — документация по найденным дефектам.
- `conftest.py` — фикстуры и настройка логирования.
- `pytest.ini` — конфигурация pytest.
- `requirements.txt` — зависимости проекта.

## Результаты тестирования

В ходе тестирования обнаружены ошибки при получении
и обновлении созданного студента.

Дополнительно проверена обработка обязательных полей
и некорректных значений при создании студента.

Описание обнаруженных дефектов и замечаний к API
доступно в [BUGS.md](doc/BUGS.md).