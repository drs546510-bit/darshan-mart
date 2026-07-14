from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('razorpay/<str:order_id>/', views.razorpay_checkout, name='razorpay_checkout'),
    path('razorpay/callback/', views.razorpay_callback, name='razorpay_callback'),
    path('stripe/<str:order_id>/', views.stripe_checkout, name='stripe_checkout'),
    path('stripe/success/<str:order_id>/', views.stripe_success, name='stripe_success'),
]
