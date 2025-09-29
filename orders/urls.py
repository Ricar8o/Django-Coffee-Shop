from django.urls import path

from .views import CreateOrderProduct, MyOrderView

urlpatterns = [
    path("my-order", MyOrderView.as_view(), name="my_order"),
    path("add-order", CreateOrderProduct.as_view(), name="add_order_product"),
]
