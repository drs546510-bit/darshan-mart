from django import forms
from .models import SellerProfile
from store.models import Product
from accounts.forms import BootstrapFormMixin


class SellerProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = SellerProfile
        fields = ['shop_name', 'shop_description', 'gstin', 'shop_logo',
                  'pickup_address', 'pickup_pincode',
                  'bank_account_holder', 'bank_account_number', 'bank_ifsc']
        widgets = {
            'shop_description': forms.Textarea(attrs={'rows': 3}),
            'pickup_address': forms.Textarea(attrs={'rows': 3}),
        }


class ProductForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'brand', 'name', 'description', 'unit', 'price',
                  'discount_price', 'stock', 'thumbnail', 'is_active', 'free_delivery']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
