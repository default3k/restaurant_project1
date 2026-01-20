# restaurant/admin.py
from django.contrib import admin
from .models import *

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'position', 'role', 'salary']
    list_filter = ['role', 'position']

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'current_stock', 'min_required', 'supplier']
    list_editable = ['current_stock']

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'chef']
    # УБРАТЬ filter_horizontal - он не работает с through моделью

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'table', 'waiter', 'order_date', 'status']
    list_filter = ['status', 'order_date']

admin.site.register(Supplier)
admin.site.register(RestaurantTable)
admin.site.register(DishIngredient)
admin.site.register(OrderItem)