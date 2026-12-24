from django.test import TestCase
from rest_framework.test import APIClient

from .models import User


class AuthTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="ali", password="parol-123-xyz")

    def test_me_requires_login(self):
        response = APIClient().get("/api/auth/me/")
        self.assertEqual(response.status_code, 401)

    def test_login_then_me(self):
        client = APIClient()
        response = client.post(
            "/api/auth/login/",
            {"username": "ali", "password": "parol-123-xyz"},
            format="json",
        )
        self.assertEqual(response.status_code, 200)
        response = client.get("/api/auth/me/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "ali")

    def test_wrong_password(self):
        response = APIClient().post(
            "/api/auth/login/",
            {"username": "ali", "password": "notogri"},
            format="json",
        )
        self.assertEqual(response.status_code, 400)
