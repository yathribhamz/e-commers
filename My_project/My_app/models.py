from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomerUser(AbstractUser):
    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('seller', 'Seller'),
    )
    SEX_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='customer')
    sex = models.CharField(max_length=10, choices=SEX_CHOICES, blank=True, null=True)

    def __str__(self):
        return self.username+ ' '+self.role

# Create your models here.
