import requests
import logging
from config.settings import Settings

class StudentsClient:
    def __init__(self):
        # Создаем сессию для сохранения заголовков
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        self.base_url = Settings.BASE_URL

    def get_all_students(self):
        logging.info(f"GET {self.base_url}/student")
        return self.session.get(f"{self.base_url}/student")

    def get_student(self, student_id):
        logging.info(f"GET {self.base_url}/student/{student_id}")
        return self.session.get(f"{self.base_url}/student/{student_id}")

    def create_student(self, payload: dict):
        logging.info(f"POST {self.base_url}/student | payload: {payload}")
        return self.session.post(f"{self.base_url}/student", json=payload)

    def update_student(self, student_id, payload: dict):
        logging.info(f"PUT {self.base_url}/student/{student_id} | payload: {payload}")
        return self.session.put(f"{self.base_url}/student/{student_id}", json=payload)

    def delete_student(self, student_id):
        logging.info(f"DELETE {self.base_url}/student/{student_id}")
        return self.session.delete(f"{self.base_url}/student/{student_id}")