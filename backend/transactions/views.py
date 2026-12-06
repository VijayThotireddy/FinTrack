from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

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