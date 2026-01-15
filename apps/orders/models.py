from django.db import models
from django.contrib.auth.models import User
from apps.products.models import Product

class Order(models.Model):
    STATUS_CHOICES = [
        ('PLACED','Placed'),
        ('SHIPPED','Shipped'),
        ('DELIVERED','Delivered'),
        ('CANCELLED','Cancelled')
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name="orders")
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='PLACED')
    

    created_at = models.DateTimeField(auto_now_add=True)

    
    def __str__(self):
        
        return f"order #{self.id} by {self.user.username}"
    
    @property
    def total_amount(self):
        return sum(item.subtotal for item in self.items.all())

class OrderItem(models.Model):

    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name="items")

    product = models.ForeignKey(Product,on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):

        return f"{self.product.name} x {self.quantity}"

    @property
    def subtotal(self):
        return self.quantity * self.price

