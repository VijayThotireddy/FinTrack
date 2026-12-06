from decimal import Decimal

from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Budget


class BudgetTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="budgetuser",
            password="TestPassword@2026",
        )

        self.other_user = User.objects.create_user(
            username="otheruser",
            password="TestPassword@2026",
        )

        self.client.force_authenticate(user=self.user)

        self.budget = Budget.objects.create(
            user=self.user,
            monthly_limit=Decimal("15000.00"),
            month=12,
            year=2026,
        )

        self.other_budget = Budget.objects.create(
            user=self.other_user,
            monthly_limit=Decimal("20000.00"),
            month=12,
            year=2026,
        )

        self.data = {
            "monthly_limit": "10000.00",
            "month": 1,
            "year": 2027,
        }

    def test_create_budget(self):

        response = self.client.post(
            "/api/budgets/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

    def test_list_own_budgets(self):

        response = self.client.get("/api/budgets/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_duplicate_budget(self):

        self.data["month"] = 12
        self.data["year"] = 2026

        response = self.client.post(
            "/api/budgets/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_update_budget(self):

        response = self.client.patch(
            f"/api/budgets/{self.budget.id}/",
            {"monthly_limit": "18000.00"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.budget.refresh_from_db()

        self.assertEqual(
            self.budget.monthly_limit,
            Decimal("18000.00"),
        )

    def test_delete_budget(self):

        response = self.client.delete(
            f"/api/budgets/{self.budget.id}/"
        )

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
            Budget.objects.filter(
                id=self.budget.id
            ).exists()
        )

    def test_negative_budget(self):

        self.data["monthly_limit"] = "-1000.00"

        response = self.client.post(
            "/api/budgets/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_invalid_month(self):

        self.data["month"] = 13

        response = self.client.post(
            "/api/budgets/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_other_user_budget_denied(self):

        response = self.client.get(
            f"/api/budgets/{self.other_budget.id}/"
        )

        self.assertEqual(response.status_code, 404)

    def test_unauthenticated_budget_request(self):

        self.client.force_authenticate(user=None)

        response = self.client.get("/api/budgets/")

        self.assertEqual(response.status_code, 401)