from django.urls import path

from .views import ProductFormView, ProductListView

urlpatterns = [
    path("create/", ProductFormView.as_view(), name="product_create"),
    path("", ProductListView.as_view(), name="product_list"),
]
