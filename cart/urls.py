from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('', views.cart_detail, name='cart_detail'),
    path('add/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('update/<int:pk>/', views.update_cart_item, name='update_cart_item'),
    path('remove/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
]
