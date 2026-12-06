from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Transaction

        fields = [
            "id",
            "description",
            "amount",
            "type",
            "category",
            "date",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]

    def validate_amount(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Amount must be greater than zero."
            )

        return value

    def validate_description(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Description cannot be empty."
            )

        return value

class SummaryQuerySerializer(serializers.Serializer):

    month = serializers.IntegerField(
        min_value=1,
        max_value=12,
        required=False,
    )

    year = serializers.IntegerField(
        min_value=1900,
        max_value=9999,
        required=False,
    )


class CategorySummarySerializer(serializers.Serializer):

    category = serializers.CharField()

    total = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )


class FinancialSummarySerializer(serializers.Serializer):

    month = serializers.IntegerField()

    year = serializers.IntegerField()

    total_income = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )

    total_expenses = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )

    balance = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
    )

    monthly_budget = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
        allow_null=True,
    )

    remaining_budget = serializers.DecimalField(
        max_digits=20,
        decimal_places=2,
        allow_null=True,
    )

    budget_utilization = serializers.DecimalField(
        max_digits=24,
        decimal_places=2,
        allow_null=True,
    )

    is_over_budget = serializers.BooleanField()

    transaction_count = serializers.IntegerField()

    category_breakdown = CategorySummarySerializer(
        many=True
    )