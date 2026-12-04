import allure
import logging

@allure.feature("Students")
@allure.title("Получение списка студентов")
def test_get_all_students(client):

    with allure.step("Получить список студентов"):
        response = client.get_all_students()

    with allure.step("Проверить HTTP статус"):
        assert response.status_code == 200

    with allure.step("Проверить тело ответа"):
        body = response.json()

        assert body["status"] == 1
        assert isinstance(body["students"], list)


@allure.feature("Students")
@allure.story("POST /student")
@allure.title("Создание студента с валидными данными")
def test_create_student(client, student_data):

    with allure.step("Создать студента"):
        response = client.create_student(student_data)

    with allure.step("Проверить код ответа"):
        assert response.status_code == 200

    body = response.json()
    student = body["student"]

    try:
        with allure.step("Проверить статус операции"):
            assert body["status"] == 1

        with allure.step("Проверить сообщение об успешном создании"):
            assert body["message"] == "Student created successfully"

        with allure.step("Проверить ID созданного студента"):
            assert type(student["id"]) is int

        with allure.step("Проверить соответствие отправленных данных"):
            for key, value in student_data.items():
                assert student[key] == value

    finally:
        with allure.step("Удалить тестовые данные"):
            cleanup = client.delete_student(student["id"])
            assert cleanup.status_code == 200
            assert cleanup.json()["status"] == 1


@allure.feature("Students")
@allure.story("GET /student/{id}")
@allure.title("Получение студента по ID")
def test_get_student_by_id(client, created_student, student_data):

    with allure.step("Получить студента по ID"):
       response = client.get_student(created_student["id"])
       logging.info(f"Response status: {response.status_code}")
       logging.info(f"Response body: {response.text}")

    with allure.step("Проверить код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить данные студента"):
        body = response.json()

        assert body["status"] == 1
        assert body["student"]["id"] == created_student["id"]

        for key, value in student_data.items():
            assert body["student"][key] == value

@allure.feature("Students")
@allure.story("PUT /student/{id}")
@allure.title("Обновление данных студента")
def test_update_student(client, created_student, student_data):

    student_id = created_student["id"]

    update_data = {
        "name": "Ivan Petrov",
        "email": student_data["email"],
        "gender": student_data["gender"],
        "status": student_data["status"]
    }

    with allure.step("Обновить данные студента"):
        response = client.update_student(student_id, update_data)

        logging.info(f"Response status: {response.status_code}")
        logging.info(f"Response body: {response.text}")

    with allure.step("Проверить код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить данные после обновления"):
        body = response.json()

        assert body["status"] == 1
        assert body["student"]["id"] == student_id

        for key, value in update_data.items():
            assert body["student"][key] == value

    with allure.step("Проверить сохранение изменений через GET"):
        response = client.get_student(student_id)

        assert response.status_code == 200

        student = response.json()["student"]

        for key, value in update_data.items():
            assert student[key] == value

@allure.feature("Students")
@allure.story("DELETE /student/{id}")
@allure.title("Удаление существующего студента")
def test_delete_student(client, student_data):

    with allure.step("Создать студента для удаления"):
        response = client.create_student(student_data)
        assert response.status_code == 200

        body = response.json()
        assert body["status"] == 1

        student_id = body["student"]["id"]

    with allure.step("Удалить студента"):
        response = client.delete_student(student_id)
        logging.info(f"Response status: {response.status_code}")
        logging.info(f"Response body: {response.text}")

    with allure.step("Проверить код ответа"):
        assert response.status_code == 200

    with allure.step("Проверить результат удаления"):
        body = response.json()

        assert body["status"] == 1
        assert body["message"] == "Student deleted successfully"

    with allure.step("Проверить отсутствие удаленного студента"):
        response = client.get_student(student_id)

        body = response.json()

        assert body["status"] == 0
        assert body["message"] == "Student not found"

