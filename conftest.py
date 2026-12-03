import pytest
import logging
import os
import sys
import allure
from config.settings import Settings


#  Настройка логирования (один раз на всю сессию)
@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    if os.path.exists(Settings.LOG_FILE):
        os.remove(Settings.LOG_FILE)
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        handlers=[
            logging.FileHandler(Settings.LOG_FILE, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

#  Заглушка для фабрики клиентов (пока не напишем client.py)
@pytest.fixture
def client_factory():
    def _create_client(role: str = "guest"):
        # Возвращаем пустой словарь-заглушку, чтобы тесты не падали
        return {}
    return _create_client

# Прикрепление логов в Allure после каждого теста
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        if os.path.exists(Settings.LOG_FILE):
            with open(Settings.LOG_FILE, "r", encoding='utf-8') as f:
                allure.attach(f.read(), name="Log", attachment_type=allure.attachment_type.TEXT)