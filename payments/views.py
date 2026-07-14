import razorpay
import stripe
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
from orders.models import Order


# ------------------------------------------------------------------
# RAZORPAY
# ------------------------------------------------------------------
@login_required
def razorpay_checkout(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    amount_paise = int(order.total_amount * 100)
    razorpay_order = client.order.create({
        'amount': amount_paise,
        'currency': 'INR',
        'payment_capture': 1,
    })
    order.payment_id = razorpay_order['id']
    order.save()

    context = {
        'order': order,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'razorpay_order_id': razorpay_order['id'],
        'amount_paise': amount_paise,
        'callback_url': request.build_absolute_uri(reverse('payments:razorpay_callback')),
    }
    return render(request, 'payments/razorpay_checkout.html', context)


@csrf_exempt
def razorpay_callback(request):
    if request.method == 'POST':
        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
        params = {
            'razorpay_order_id': request.POST.get('razorpay_order_id'),
            'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
            'razorpay_signature': request.POST.get('razorpay_signature'),
        }
        try:
            client.utility.verify_payment_signature(params)
            order = get_object_or_404(Order, payment_id=params['razorpay_order_id'])
            order.is_paid = True
            order.status = Order.Status.PLACED
            order.payment_id = params['razorpay_payment_id']
            order.save()
            order.buyer.cart.items.all().delete()
            messages.success(request, f"Payment successful! Order {order.order_id} confirmed.")
            return redirect('orders:order_success', order_id=order.order_id)
        except razorpay.errors.SignatureVerificationError:
            messages.error(request, "Payment verification failed. Please try again.")
            return redirect('orders:checkout')
    return redirect('orders:checkout')


# ------------------------------------------------------------------
# STRIPE
# ------------------------------------------------------------------
@login_required
def stripe_checkout(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    stripe.api_key = settings.STRIPE_SECRET_KEY

    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'inr',
                'product_data': {'name': f"Darshan Mart Order {order.order_id}"},
                'unit_amount': int(order.total_amount * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=request.build_absolute_uri(
            reverse('payments:stripe_success', args=[order.order_id])) + '?session_id={CHECKOUT_SESSION_ID}',
        cancel_url=request.build_absolute_uri(reverse('orders:checkout')),
    )
    order.payment_id = session.id
    order.save()
    return redirect(session.url, code=303)


@login_required
def stripe_success(request, order_id):
    order = get_object_or_404(Order, order_id=order_id, buyer=request.user)
    order.is_paid = True
    order.status = Order.Status.PLACED
    order.save()
    order.buyer.cart.items.all().delete()
    messages.success(request, f"Payment successful! Order {order.order_id} confirmed.")
    return redirect('orders:order_success', order_id=order.order_id)
