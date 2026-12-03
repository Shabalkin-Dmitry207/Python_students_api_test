import logging


def test_check_logging_and_allure(client_factory):
    # Вызываем нашу заглушку из conftest.py
    client = client_factory("admin")

    # Пишем сообщение в лог
    logging.info("=== ЭТО ТЕСТОВЫЙ ЛОГ ДЛЯ ПРОВЕРКИ ===")

    # Просто проверяем, что заглушка вернула словарь
    assert isinstance(client, dict)