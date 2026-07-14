from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from cart.models import Cart
from accounts.models import Address
from .models import Order, OrderItem


@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    if cart.items.count() == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect('store:product_list')

    addresses = request.user.addresses.all()
    delivery_charge = 0 if cart.total_price >= 499 else 40

    if request.method == 'POST':
        address_id = request.POST.get('address')
        payment_method = request.POST.get('payment_method')
        address = get_object_or_404(Address, pk=address_id, user=request.user)

        with transaction.atomic():
            order = Order.objects.create(
                buyer=request.user,
                address=address,
                payment_method=payment_method,
                total_amount=cart.total_price + delivery_charge,
                delivery_charge=delivery_charge,
                status=Order.Status.PENDING if payment_method != 'cod' else Order.Status.PLACED,
                is_paid=(payment_method == 'cod' and False) or False,
            )
            for item in cart.items.select_related('product'):
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    seller=item.product.seller,
                    product_name=item.product.name,
                    price=item.product.display_price,
                    quantity=item.quantity,
                )
                item.product.stock = max(item.product.stock - item.quantity, 0)
                item.product.save()

            if payment_method == 'cod':
                cart.items.all().delete()
                messages.success(request, f"Order {order.order_id} placed successfully! Pay cash on delivery.")
                return redirect('orders:order_success', order_id=order.order_id)
            elif payment_method == 'razorpay':
                return redirect('payments:razorpay_checkout', order_id=order.order_id)
            elif payment_method == 'stripe':
                return redirect('payments:stripe_checkout', order_id=order.order_id)

    return render(request, 'orders/checkout.html', {
        'cart': cart, 'addresses': addresses, 'delivery_charge': delivery_charge,
    })


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    return render(request, 'orders/order_success.html', {'order': order})


@login_required
def order_list(request):
    orders = Order.objects.filter(buyer=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def cancel_order(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    if order.status in [Order.Status.PLACED, Order.Status.PACKED, Order.Status.PENDING]:
        order.status = Order.Status.CANCELLED
        order.save()
        messages.info(request, f"Order {order.order_id} has been cancelled.")
    else:
        messages.error(request, "This order can no longer be cancelled.")
    return redirect('orders:order_list')
