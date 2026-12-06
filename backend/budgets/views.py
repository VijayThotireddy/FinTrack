from django.db import IntegrityError, transaction
from rest_framework import viewsets, serializers
from rest_framework.permissions import IsAuthenticated

from .models import Budget
from .serializers import BudgetSerializer


class BudgetViewSet(viewsets.ModelViewSet):

    serializer_class = BudgetSerializer

    permission_classes = [IsAuthenticated]

    filterset_fields = ["month", "year"]

    ordering_fields = [
        "month",
        "year",
        "monthly_limit",
    ]

    ordering = ["-year", "-month"]

    def get_queryset(self):

        if getattr(self, "swagger_fake_view", False):
            return Budget.objects.none()

        return Budget.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        try:
            with transaction.atomic():
                serializer.save(
                    user=self.request.user
                )

        except IntegrityError:
            raise serializers.ValidationError(
                "Unable to create budget. "
                "A monthly budget may already exist."
            )

    def perform_update(self, serializer):

        try:
            with transaction.atomic():
                serializer.save()

        except IntegrityError:
            raise serializers.ValidationError(
                "Unable to update budget. "
                "Check for duplicate monthly budgets."
            )