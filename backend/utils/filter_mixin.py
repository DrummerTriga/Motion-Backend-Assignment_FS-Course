from django.db.models import Q


class FilterMixin:
    filter_fields = {}

    def get_queryset(self):
        queryset = super().get_queryset()
        filters = Q()

        for param, lookup_field in self.filter_fields.items():
            if value := self.request.query_params.get(param):
                condition = {lookup_field: value}
                filters &= Q(**condition)

        return queryset.filter(filters)
