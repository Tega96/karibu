from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    is_active = models.BooleanField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    image_url = models.ImageField(upload_to='products/', blank=True, null=True)
    is_main = models.BooleanField()


class Product(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    category = models.ForeignKey(Category)
    product_image = models.ForeignKey(ProductImage)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    @property
    def in_stock(self):
        return self.stock > 0
    
    def __str__(self):
        return self.name


class Store(models.Model):
    name = models.CharField(max_length=100)
    product = models.ForeignKey(Product, related_name="store")
    owner = models.ForeignKey(User, related_name="store")

    def __str__(self):
        return f"name"
    
