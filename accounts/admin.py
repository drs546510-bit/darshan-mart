from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Address


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_seller_approved', 'is_staff', 'created_at')
    list_filter = ('role', 'is_seller_approved', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Darshan Mart Info', {'fields': ('role', 'phone', 'profile_pic', 'is_seller_approved')}),
    )


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'village_town', 'district', 'pincode', 'is_default')
    list_filter = ('district', 'address_type')
    search_fields = ('full_name', 'village_town', 'pincode')
