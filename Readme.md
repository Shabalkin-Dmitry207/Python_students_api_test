# Students API Test Framework

Автотесты для проверки CRUD-операций (GET, POST, PUT, DELETE) сервиса управления студентами (`http://194.87.126`).

## Требования

- Python 3.9+
- Allure Commandline (или Allure 3 через Node.js)
- Make (опционально)

## Установка и запуск

1. Клонировать репозиторий и перейти в папку проекта:
```bash
git clone <URL_вашего_репозитория>
cd students-api-tests
```

2. Создать виртуальное окружение и установить зависимости:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. Запустить тесты и открыть отчет:
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

### Запуск через Makefile

- `make test` — запуск тестов
- `make clean` — очистка папок с отчетами
- `make report` — генерация и открытие отчета Allure
- `make all` — полный прогон с очисткой и открытием отчета

## Структура проекта

- `client/` — API-клиент для работы со Students API
- `config/` — настройки окружения
- `doc/BUGS.md` — баг-репорты по найденным дефектам
- `tests/` — позитивные и негативные тесты
- `utils/` — генератор тестовых данных
- `conftest.py` — фикстуры и настройка логирования
