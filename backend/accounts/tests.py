from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status


class AuthenticationTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="existinguser",
            email="existing@example.com",
            password="SecureTest@2026",
        )

        self.register_data = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "SecureTest@2026",
            "confirm_password": "SecureTest@2026",
        }

    def test_register_success(self):

        response = self.client.post(
            "/api/register/",
            self.register_data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED,
        )

        self.assertTrue(
            User.objects.filter(
                username="newuser"
            ).exists()
        )

        self.assertNotIn("password", response.data)

    def test_duplicate_username(self):

        self.register_data["username"] = "existinguser"

        response = self.client.post(
            "/api/register/",
            self.register_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_duplicate_email(self):

        self.register_data["email"] = (
            "existing@example.com"
        )

        response = self.client.post(
            "/api/register/",
            self.register_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_password_mismatch(self):

        self.register_data["confirm_password"] = (
            "DifferentPassword@2026"
        )

        response = self.client.post(
            "/api/register/",
            self.register_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_weak_password(self):

        self.register_data["password"] = "123"
        self.register_data["confirm_password"] = "123"

        response = self.client.post(
            "/api/register/",
            self.register_data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_login_success(self):

        response = self.client.post(
            "/api/token/",
            {
                "username": "existinguser",
                "password": "SecureTest@2026",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_invalid_login(self):

        response = self.client.post(
            "/api/token/",
            {
                "username": "existinguser",
                "password": "WrongPassword",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 401)

    def test_profile_authenticated(self):

        login = self.client.post(
            "/api/token/",
            {
                "username": "existinguser",
                "password": "SecureTest@2026",
            },
            format="json",
        )

        self.client.credentials(
            HTTP_AUTHORIZATION=(
                f"Bearer {login.data['access']}"
            )
        )

        response = self.client.get("/api/profile/")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["username"],
            "existinguser",
        )

    def test_profile_unauthenticated(self):

        response = self.client.get("/api/profile/")

        self.assertEqual(response.status_code, 401)

    def test_refresh_token(self):

        login = self.client.post(
            "/api/token/",
            {
                "username": "existinguser",
                "password": "SecureTest@2026",
            },
            format="json",
        )

        response = self.client.post(
            "/api/token/refresh/",
            {"refresh": login.data["refresh"]},
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.assertIn("access", response.data)