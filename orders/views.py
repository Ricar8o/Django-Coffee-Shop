from django.views.generic import DateDetailView
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Order


class MyOrderView(LoginRequiredMixin, DateDetailView):
    model = Order
    template_name = "orders/my_order.html"
    context_object_name = "order"

    def get_object(self, queryset=None):

        if not self.request.user.is_authenticated:
            return None

        return (
            Order.objects.filter(
                is_active=True,
                user=self.request.user
            )
            .order_by("-order_date")
            .first()
        )