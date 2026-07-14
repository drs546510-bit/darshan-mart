from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count
from accounts.models import User
from store.models import Product
from orders.models import OrderItem, Order
from .models import SellerProfile
from .forms import SellerProfileForm, ProductForm


def seller_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != User.Role.SELLER:
            messages.error(request, "You need a seller account to access this page.")
            return redirect('core:home')
        return view_func(request, *args, **kwargs)
    return login_required(wrapper)


@login_required
def become_seller_register(request):
    if hasattr(request.user, 'seller_profile'):
        return redirect('sellers:dashboard')

    if request.method == 'POST':
        form = SellerProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            request.user.role = User.Role.SELLER
            request.user.save()
            messages.success(request, "Your seller shop was registered! It's pending admin approval, but you can already add products.")
            return redirect('sellers:dashboard')
    else:
        form = SellerProfileForm()
    return render(request, 'sellers/register.html', {'form': form})


@seller_required
def dashboard(request):
    profile = get_object_or_404(SellerProfile, user=request.user)
    products = Product.objects.filter(seller=request.user)
    order_items = OrderItem.objects.filter(seller=request.user)

    total_sales = order_items.aggregate(total=Sum('price'))['total'] or 0
    total_orders = order_items.values('order').distinct().count()
    total_products = products.count()
    low_stock = products.filter(stock__lte=5, stock__gt=0).count()

    recent_items = order_items.select_related('order', 'product').order_by('-order__created_at')[:10]

    return render(request, 'sellers/dashboard.html', {
        'profile': profile,
        'products': products[:8],
        'total_sales': total_sales,
        'total_orders': total_orders,
        'total_products': total_products,
        'low_stock': low_stock,
        'recent_items': recent_items,
    })


@seller_required
def product_list(request):
    products = Product.objects.filter(seller=request.user)
    return render(request, 'sellers/product_list.html', {'products': products})


@seller_required
def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, f"Product '{product.name}' added successfully!")
            return redirect('sellers:product_list')
    else:
        form = ProductForm()
    return render(request, 'sellers/product_form.html', {'form': form, 'action': 'Add'})


@seller_required
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully!")
            return redirect('sellers:product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'sellers/product_form.html', {'form': form, 'action': 'Edit'})


@seller_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk, seller=request.user)
    product.delete()
    messages.info(request, "Product removed from your shop.")
    return redirect('sellers:product_list')


@seller_required
def seller_orders(request):
    order_items = OrderItem.objects.filter(seller=request.user).select_related('order').order_by('-order__created_at')
    return render(request, 'sellers/orders.html', {'order_items': order_items, 'status_choices': Order.Status.choices})


@seller_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, order_id=order_id)
    # Only allow if this seller actually has an item in this order
    if not OrderItem.objects.filter(order=order, seller=request.user).exists():
        messages.error(request, "You don't have permission to update this order.")
        return redirect('sellers:seller_orders')

    if request.method == 'POST':
        new_status = request.POST.get('status')
        valid_statuses = dict(Order.Status.choices)
        if new_status in valid_statuses:
            order.status = new_status
            if new_status == Order.Status.DELIVERED:
                order.is_paid = True  # COD gets marked paid on delivery
            order.save()
            messages.success(request, f"Order {order.order_id} marked as '{valid_statuses[new_status]}'.")
        else:
            messages.error(request, "Invalid status selected.")
    return redirect('sellers:seller_orders')
