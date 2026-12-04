import unittest

from app import app


class HealthTests(unittest.TestCase):
    def test_health_returns_ok(self):
        with app.test_client() as client:
            response = client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok"})

class StudentTests(unittest.TestCase):
    def test_list_students_returns_sample_student(self):
        with app.test_client() as client:
            response = client.get("/students")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json(),
            [{"id": 1, "name": "Sample Student"}],
        )
