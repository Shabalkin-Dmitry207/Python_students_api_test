import pytest
import logging
import os
import sys
import allure
from config.settings import Settings
from api.client import StudentsClient
from utils.data_generator import generate_student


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

@pytest.fixture
def client():
    client = StudentsClient()
    yield client
    client.session.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        if os.path.exists(Settings.LOG_FILE):
            with open(Settings.LOG_FILE, "r", encoding='utf-8') as f:
                allure.attach(f.read(), name="Log", attachment_type=allure.attachment_type.TEXT)

@pytest.fixture
def student_data():
    return generate_student()


@pytest.fixture
def created_student(client, student_data):
    response = client.create_student(student_data)

    logging.info(f"Response body: {response.text}")

    assert response.status_code == 200

    body = response.json()
    assert body["status"] == 1

    student = body["student"]

    yield student

    response = client.delete_student(student["id"])
    assert response.status_code == 200
    assert response.json()["status"] == 1