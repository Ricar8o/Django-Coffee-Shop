from django.urls import reverse_lazy
from django.views import generic

from .forms import ProductForm


class ProductFormView(generic.FormView):
    template_name = "products/create.html"
    form_class = ProductForm
    success_url = reverse_lazy("product_create")
    

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    
