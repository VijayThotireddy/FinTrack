from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated


from decimal import Decimal

from django.db.models import Sum, Q
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response

from drf_spectacular.utils import extend_schema

from budgets.models import Budget

from .serializers import (
    SummaryQuerySerializer,
    FinancialSummarySerializer,
)

from .models import Transaction
from .serializers import TransactionSerializer
from .filters import TransactionFilter


class TransactionViewSet(viewsets.ModelViewSet):

    serializer_class = TransactionSerializer

    permission_classes = [IsAuthenticated]

    filterset_class = TransactionFilter

    search_fields = [
        "description",
        "category",
    ]

    ordering_fields = [
        "date",
        "amount",
        "created_at",
    ]

    ordering = ["-date", "-id"]

    def get_queryset(self):

        if getattr(self, "swagger_fake_view", False):
            return Transaction.objects.none()

        return Transaction.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )

class FinancialSummaryView(APIView):

    permission_classes = [IsAuthenticated]

    @extend_schema(
        parameters=[SummaryQuerySerializer],
        responses=FinancialSummarySerializer,
    )
    def get(self, request):

        query_serializer = SummaryQuerySerializer(
            data=request.query_params
        )

        query_serializer.is_valid(
            raise_exception=True
        )

        today = timezone.localdate()

        month = query_serializer.validated_data.get(
            "month",
            today.month,
        )

        year = query_serializer.validated_data.get(
            "year",
            today.year,
        )

        transactions = Transaction.objects.filter(
            user=request.user,
            date__month=month,
            date__year=year,
        )

        totals = transactions.aggregate(

            total_income=Sum(
                "amount",
                filter=Q(type="income"),
            ),

            total_expenses=Sum(
                "amount",
                filter=Q(type="expense"),
            ),
        )

        total_income = (
            totals["total_income"]
            or Decimal("0.00")
        )

        total_expenses = (
            totals["total_expenses"]
            or Decimal("0.00")
        )

        balance = total_income - total_expenses

        category_breakdown = list(
            transactions.filter(type="expense")
            .values("category")
            .annotate(total=Sum("amount"))
            .order_by("-total")
        )

        budget = Budget.objects.filter(
            user=request.user,
            month=month,
            year=year,
        ).first()

        monthly_budget = None
        remaining_budget = None
        budget_utilization = None
        is_over_budget = False

        if budget:

            monthly_budget = budget.monthly_limit

            remaining_budget = (
                monthly_budget - total_expenses
            )

            budget_utilization = (
                total_expenses
                / monthly_budget
                * Decimal("100")
            ).quantize(Decimal("0.01"))

            is_over_budget = (
                total_expenses > monthly_budget
            )

        data = {
            "month": month,
            "year": year,
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": balance,
            "monthly_budget": monthly_budget,
            "remaining_budget": remaining_budget,
            "budget_utilization": budget_utilization,
            "is_over_budget": is_over_budget,
            "transaction_count": transactions.count(),
            "category_breakdown": category_breakdown,
        }

        serializer = FinancialSummarySerializer(data)

        return Response(serializer.data)