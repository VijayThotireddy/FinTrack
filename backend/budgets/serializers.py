from rest_framework import serializers
from .models import Budget


class BudgetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Budget

        fields = [
            "id",
            "monthly_limit",
            "month",
            "year",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]

    def validate_monthly_limit(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Budget must be greater than zero."
            )

        return value

    def validate(self, attrs):

        user = self.context["request"].user

        month = attrs.get(
            "month",
            getattr(self.instance, "month", None),
        )

        year = attrs.get(
            "year",
            getattr(self.instance, "year", None),
        )

        budgets = Budget.objects.filter(
            user=user,
            month=month,
            year=year,
        )

        if self.instance:
            budgets = budgets.exclude(
                pk=self.instance.pk
            )

        if budgets.exists():
            raise serializers.ValidationError(
                "A budget already exists for this month and year."
            )

        return attrs