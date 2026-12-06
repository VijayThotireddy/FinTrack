from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Transaction(models.Model):

    TYPE_CHOICES = [
        ("income", "Income"),
        ("expense", "Expense"),
    ]

    CATEGORY_CHOICES = [
        ("Salary", "Salary"),
        ("Freelance", "Freelance"),
        ("Business", "Business"),
        ("Food", "Food"),
        ("Rent", "Rent"),
        ("Travel", "Travel"),
        ("Shopping", "Shopping"),
        ("Health", "Health"),
        ("Education", "Education"),
        ("Entertainment", "Entertainment"),
        ("Utilities", "Utilities"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="transactions",
    )

    description = models.CharField(max_length=255)

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    type = models.CharField(
        max_length=10,
        choices=TYPE_CHOICES,
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES,
    )

    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-id"]

        indexes = [
            models.Index(fields=["user", "date"]),
        ]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gt=0),
                name="transaction_positive_amount",
            ),
            models.CheckConstraint(
                condition=models.Q(type__in=["income", "expense"]),
                name="transaction_valid_type",
            ),
        ]

    def __str__(self):
        return f"{self.description} - {self.amount}"