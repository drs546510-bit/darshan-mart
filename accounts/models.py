"""
Darshan Mart - Accounts models
Custom User model supporting Buyer, Seller and Admin roles.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        BUYER = 'buyer', 'Buyer'
        SELLER = 'seller', 'Seller'
        ADMIN = 'admin', 'Admin'

    role = models.CharField(max_length=10, choices=Role.choices, default=Role.BUYER)
    phone = models.CharField(max_length=15, blank=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    is_seller_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

    @property
    def is_buyer(self):
        return self.role == self.Role.BUYER

    @property
    def is_seller(self):
        return self.role == self.Role.SELLER


class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=15)
    house_no = models.CharField(max_length=255, verbose_name="House No / Street")
    village_town = models.CharField(max_length=120, verbose_name="Village / Town")
    taluk = models.CharField(max_length=120, blank=True)
    district = models.CharField(max_length=120)
    state = models.CharField(max_length=120, default='Karnataka')
    pincode = models.CharField(max_length=10)
    address_type = models.CharField(max_length=10, choices=[('home', 'Home'), ('work', 'Work')], default='home')
    is_default = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.full_name}, {self.village_town}, {self.district}"

    class Meta:
        verbose_name_plural = "Addresses"
