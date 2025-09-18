from django.db import models
from django.contrib.auth.models import User

from products.models import Product

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"id: {self.id}, user: {self.user}, is_active: {self.is_active}"
        )
    
    def total_cost(self):
        return sum(item.total_price() for item in self.order_products.all())
    
class OrderProduct(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="order_products")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="product_orders")
    quantity = models.IntegerField()

    def __str__(self):
        return (
            f"order: {self.order}, product: {self.product}, quantity: {self.quantity}"
        )

    def total_price(self):
        return self.product.price * self.quantity