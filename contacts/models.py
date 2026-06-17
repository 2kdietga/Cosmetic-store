from django.db import models

from products.models import Product


class ContactRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'Mới'),
        ('contacted', 'Đã liên hệ'),
        ('closed', 'Đã xử lý'),
    ]

    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, blank=True, null=True)
    note = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} - {self.phone}'

# Create your models here.
