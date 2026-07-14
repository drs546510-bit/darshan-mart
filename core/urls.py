from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/approve-seller/<int:pk>/', views.approve_seller, name='approve_seller'),
    path('dashboard/reject-seller/<int:pk>/', views.reject_seller, name='reject_seller'),
]
