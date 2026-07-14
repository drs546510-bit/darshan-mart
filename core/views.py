from django.shortcuts import render, get_object_or_404, redirect
from django.conf import settings
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Sum
from store.models import Category, Product
from accounts.models import User
from orders.models import Order
from sellers.models import SellerProfile


def home(request):
    categories = Category.objects.all()[:12]
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:8]
    grocery_products = Product.objects.filter(is_active=True, category__is_grocery=True)[:8]
    new_arrivals = Product.objects.filter(is_active=True).order_by('-created_at')[:8]
    deals = Product.objects.filter(is_active=True, discount_price__isnull=False).order_by('-created_at')[:8]

    return render(request, 'core/home.html', {
        'categories': categories,
        'featured_products': featured_products,
        'grocery_products': grocery_products,
        'new_arrivals': new_arrivals,
        'deals': deals,
    })


def about(request):
    return render(request, 'core/about.html', {'builder': settings.BUILDER_INFO})


def contact(request):
    return render(request, 'core/contact.html')


@staff_member_required
def admin_dashboard(request):
    total_sales = Order.objects.filter(is_paid=True).aggregate(total=Sum('total_amount'))['total'] or 0
    stats = {
        'total_users': User.objects.count(),
        'total_buyers': User.objects.filter(role='buyer').count(),
        'total_sellers': User.objects.filter(role='seller').count(),
        'total_products': Product.objects.count(),
        'total_orders': Order.objects.count(),
        'total_sales': total_sales,
        'pending_sellers': SellerProfile.objects.filter(is_approved=False).count(),
    }
    pending_sellers = SellerProfile.objects.filter(is_approved=False).select_related('user').order_by('-created_at')
    approved_sellers = SellerProfile.objects.filter(is_approved=True).select_related('user').order_by('-created_at')[:10]
    recent_orders = Order.objects.select_related('buyer').order_by('-created_at')[:10]

    return render(request, 'core/admin_dashboard.html', {
        'stats': stats,
        'pending_sellers': pending_sellers,
        'approved_sellers': approved_sellers,
        'recent_orders': recent_orders,
    })


@staff_member_required
def approve_seller(request, pk):
    seller_profile = get_object_or_404(SellerProfile, pk=pk)
    seller_profile.is_approved = True
    seller_profile.save()
    messages.success(request, f"'{seller_profile.shop_name}' has been approved and can now sell on Darshan Mart.")
    return redirect('core:admin_dashboard')


@staff_member_required
def reject_seller(request, pk):
    seller_profile = get_object_or_404(SellerProfile, pk=pk)
    shop_name = seller_profile.shop_name
    user = seller_profile.user
    seller_profile.delete()
    user.role = User.Role.BUYER
    user.save()
    messages.info(request, f"'{shop_name}' registration was rejected. The user is now a regular buyer.")
    return redirect('core:admin_dashboard')
