import django_filters
from .models import Transaction


class TransactionFilter(django_filters.FilterSet):

    month = django_filters.NumberFilter(
        field_name="date",
        lookup_expr="month",
    )

    year = django_filters.NumberFilter(
        field_name="date",
        lookup_expr="year",
    )

    start_date = django_filters.DateFilter(
        field_name="date",
        lookup_expr="gte",
    )

    end_date = django_filters.DateFilter(
        field_name="date",
        lookup_expr="lte",
    )

    class Meta:
        model = Transaction

        fields = [
            "type",
            "category",
            "month",
            "year",
            "start_date",
            "end_date",
        ]