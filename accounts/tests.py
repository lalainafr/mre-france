from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class AuthenticationTests(TestCase):
    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(reverse("accounts:register"), {
            "username": "alice",
            "first_name": "Alice",
            "last_name": "Martin",
            "email": "alice@example.com",
            "password1": "S3cure-test-password!",
            "password2": "S3cure-test-password!",
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="alice").exists())
        self.assertIn("_auth_user_id", self.client.session)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_login_with_email(self):
        User.objects.create_user(username="bob", email="bob@example.com", password="S3cure-test-password!")
        response = self.client.post(reverse("accounts:login"), {
            "username": "bob@example.com",
            "password": "S3cure-test-password!",
        })
        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)
