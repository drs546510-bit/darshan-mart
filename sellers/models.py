from django.db import models
from django.conf import settings


class SellerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='seller_profile')
    shop_name = models.CharField(max_length=150)
    shop_description = models.TextField(blank=True)
    gstin = models.CharField(max_length=15, blank=True, help_text="GST Identification Number (optional)")
    shop_logo = models.ImageField(upload_to='shops/', blank=True, null=True)
    pickup_address = models.TextField()
    pickup_pincode = models.CharField(max_length=10)
    bank_account_holder = models.CharField(max_length=150, blank=True)
    bank_account_number = models.CharField(max_length=30, blank=True)
    bank_ifsc = models.CharField(max_length=15, blank=True)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.shop_name
