from decimal import Decimal

from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Transaction
from budgets.models import Budget


class TransactionTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="user1",
            password="TestPassword@2026",
        )

        self.other_user = User.objects.create_user(
            username="user2",
            password="TestPassword@2026",
        )

        self.client.force_authenticate(user=self.user)

        self.transaction = Transaction.objects.create(
            user=self.user,
            description="Groceries",
            amount=Decimal("2000.00"),
            type="expense",
            category="Food",
            date="2026-12-06",
        )

        self.other_transaction = Transaction.objects.create(
            user=self.other_user,
            description="Private Expense",
            amount=Decimal("500.00"),
            type="expense",
            category="Shopping",
            date="2026-12-06",
        )

        self.data = {
            "description": "Monthly Salary",
            "amount": "25000.00",
            "type": "income",
            "category": "Salary",
            "date": "2026-12-06",
        }

    def test_create_transaction(self):

        response = self.client.post(
            "/api/transactions/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

    def test_transaction_owner(self):

        response = self.client.post(
            "/api/transactions/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

        transaction = Transaction.objects.get(
            id=response.data["id"]
        )

        self.assertEqual(transaction.user, self.user)

    def test_list_transactions(self):

        response = self.client.get(
            "/api/transactions/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_retrieve_transaction(self):

        response = self.client.get(
            f"/api/transactions/{self.transaction.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_update_transaction(self):

        response = self.client.put(
            f"/api/transactions/{self.transaction.id}/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.transaction.refresh_from_db()

        self.assertEqual(
            self.transaction.amount,
            Decimal("25000.00"),
        )

    def test_partial_update(self):

        response = self.client.patch(
            f"/api/transactions/{self.transaction.id}/",
            {"amount": "3000.00"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)

        self.transaction.refresh_from_db()

        self.assertEqual(
            self.transaction.amount,
            Decimal("3000.00"),
        )

    def test_delete_transaction(self):

        response = self.client.delete(
            f"/api/transactions/{self.transaction.id}/"
        )

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
            Transaction.objects.filter(
                id=self.transaction.id
            ).exists()
        )

    def test_negative_amount(self):

        self.data["amount"] = "-100.00"

        response = self.client.post(
            "/api/transactions/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_zero_amount(self):

        self.data["amount"] = "0.00"

        response = self.client.post(
            "/api/transactions/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_invalid_category(self):

        self.data["category"] = "InvalidCategory"

        response = self.client.post(
            "/api/transactions/",
            self.data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

    def test_filter_category(self):

        response = self.client.get(
            "/api/transactions/?category=Food"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["category"],
            "Food",
        )

    def test_search_transaction(self):

        response = self.client.get(
            "/api/transactions/?search=Groceries"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_other_user_retrieve_denied(self):

        response = self.client.get(
            f"/api/transactions/{self.other_transaction.id}/"
        )

        self.assertEqual(response.status_code, 404)

    def test_other_user_update_denied(self):

        response = self.client.patch(
            f"/api/transactions/{self.other_transaction.id}/",
            {"amount": "100.00"},
            format="json",
        )

        self.assertEqual(response.status_code, 404)

    def test_other_user_delete_denied(self):

        response = self.client.delete(
            f"/api/transactions/{self.other_transaction.id}/"
        )

        self.assertEqual(response.status_code, 404)


class FinancialSummaryTests(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="summaryuser",
            password="TestPassword@2026",
        )

        self.client.force_authenticate(user=self.user)

        records = [
            ("Salary", "25000.00", "income", "Salary"),
            ("Rent", "6000.00", "expense", "Rent"),
            ("Groceries", "2000.00", "expense", "Food"),
        ]

        for description, amount, kind, category in records:

            Transaction.objects.create(
                user=self.user,
                description=description,
                amount=Decimal(amount),
                type=kind,
                category=category,
                date="2026-12-06",
            )

        self.budget = Budget.objects.create(
            user=self.user,
            monthly_limit=Decimal("15000.00"),
            month=12,
            year=2026,
        )

        self.url = "/api/summary/?month=12&year=2026"

    def test_financial_totals(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["total_income"],
            "25000.00",
        )

        self.assertEqual(
            response.data["total_expenses"],
            "8000.00",
        )

        self.assertEqual(
            response.data["balance"],
            "17000.00",
        )

    def test_budget_calculations(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["remaining_budget"],
            "7000.00",
        )

        self.assertEqual(
            response.data["budget_utilization"],
            "53.33",
        )

    def test_category_breakdown(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        categories = {
            item["category"]: item["total"]
            for item in response.data["category_breakdown"]
        }

        self.assertEqual(categories["Rent"], "6000.00")
        self.assertEqual(categories["Food"], "2000.00")

    def test_over_budget(self):

        self.budget.monthly_limit = Decimal("5000.00")
        self.budget.save()

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            response.data["is_over_budget"]
        )

        self.assertEqual(
            response.data["remaining_budget"],
            "-3000.00",
        )

    def test_empty_month(self):

        response = self.client.get(
            "/api/summary/?month=1&year=2027"
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["total_income"],
            "0.00",
        )

        self.assertEqual(
            response.data["total_expenses"],
            "0.00",
        )

        self.assertIsNone(
            response.data["monthly_budget"]
        )

        self.assertEqual(
            response.data["category_breakdown"],
            [],
        )

    def test_invalid_month(self):

        response = self.client.get(
            "/api/summary/?month=13&year=2026"
        )

        self.assertEqual(response.status_code, 400)