from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('employees/', views.employee_list, name='employee_list'),
    path('ingredients/', views.ingredient_list, name='ingredient_list'),
    path('dishes/', views.dish_list, name='dish_list'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/create/', views.create_order, name='create_order'),
    path('search/', views.search, name='search'),
]