from django.urls import path
from rest_framework.routers import SimpleRouter

from .views import (
    TransactionViewSet,
    FinancialSummaryView,
)


router = SimpleRouter()

router.register(
    "transactions",
    TransactionViewSet,
    basename="transaction",
)

urlpatterns = [

    path(
        "summary/",
        FinancialSummaryView.as_view(),
        name="financial-summary",
    ),

] + router.urls