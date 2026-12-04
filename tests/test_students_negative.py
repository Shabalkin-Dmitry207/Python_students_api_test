import allure
import pytest
import logging

from allure_pytest.utils import allure_title


@allure.feature("Students")
@allure.story("POST /student")
@allure.title("Создание студента без обязательного поля {field}")
@pytest.mark.parametrize("field", [
    "name",
    "email",
    "phone_no",
    "gender",
    "status"
])
def test_create_student_without_required_field(client, student_data, field):

    with allure.step(f"Удалить обязательное поле {field}"):
        payload = student_data.copy()
        payload.pop(field)

    with allure.step("Отправить запрос на создание студента"):
        response = client.create_student(payload)

        logging.info(f"Response status: {response.status_code}")
        logging.info(f"Response body: {response.text}")

    with allure.step("Проверить отклонение запроса"):
        body = response.json()

        try:
            assert response.status_code < 500
            assert body["status"] == 0
            assert "message" in body
        finally:
            if body.get("status") == 1 and "student" in body:
                client.delete_student(body["student"]["id"])

@allure.feature("Students")
@allure.story("POST /student")
@allure.title("Создание студента с невалидным значением поля {field}: {invalid_value}")
@pytest.mark.parametrize("field, invalid_value", [
    ("name", "7894ffs65"),
    ("name", ""),
    ("email", "sdhfncvx"),
    ("email", ""),
    ("phone_no", "dsdsdsddsd"),
    ("phone_no", "123"),
    ("gender", "sex"),
    ("status", "active"),
    ("status", 99)
])
def test_create_student_with_invalid_field(client, student_data, field, invalid_value):
    with allure.step(f"Установить невалидное значение для поля {field}: {invalid_value}"):
        payload = student_data.copy()
        payload[field] = invalid_value

    with allure.step("Отправить запрос на создание студента"):
        response = client.create_student(payload)
        logging.info(f"Response status: {response.status_code}")
        logging.info(f"Response body: {response.text}")

    with allure.step("Проверить отклонение запроса"):
        body = response.json()
        try:
            assert response.status_code < 500
            assert body["status"] == 0
            assert "message" in body
        finally:
            if body.get("status") == 1 and "student" in body:
                client.delete_student(body["student"]["id"])