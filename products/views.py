from django.urls import reverse_lazy
from django.views import generic

from .models import Product

from .forms import ProductForm


class ProductFormView(generic.FormView):
    template_name = "products/create.html"
    form_class = ProductForm
    success_url = reverse_lazy("product_list")

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class ProductListView(generic.TemplateView):
    template_name = "products/index.html"

    def get_context_data(self):
        products = Product.objects.order_by("name")
        return {
            "products": products,
        }
