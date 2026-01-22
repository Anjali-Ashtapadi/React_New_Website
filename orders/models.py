from django.db import models
from products.models import Product
from accounts.models import User
# Create your models here.

class Cart(models.Model):
  user = models. OneToOneField(User,on_delete=models.CASCADE)

  def __str__(self):
    return str(self.user)
  
class CartItem(models.Model):
  cart = models.ForeignKey(Cart,on_delete=models.CASCADE, related_name='items')
  product = models.ForeignKey(Product,on_delete=models.CASCADE)
  quantity = models.PositiveIntegerField(default=1)

  def __str__(self):
    return f'{self.product.name} ({self.quantity})'


class Order(models.Model):

  STATUS_CHOICES = (
    ('Pending','Pending'),
    ('paid','Paid'),
    ('Shipped','Shipped'),
    ('Delivered','Delivered'),
  )
  user = models.ForeignKey(User,on_delete=models.CASCADE)
  total_price = models.DecimalField(max_digits=10,decimal_places=2)
  status = models.CharField(max_length=20,choices = STATUS_CHOICES,default='Pending' )
  created_at = models.DateTimeField(auto_now_add = True)

  def __str__(self):
    return f'Order #{self.id}'
