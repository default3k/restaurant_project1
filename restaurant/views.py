from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from .models import *

def home(request):
    return render(request, 'restaurant/home.html')

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'restaurant/employee_list.html', {'employees': employees})

def ingredient_list(request):
    ingredients = Ingredient.objects.all()
    low_stock = ingredients.filter(current_stock__lt=models.F('min_required'))
    return render(request, 'restaurant/ingredient_list.html', {
        'ingredients': ingredients,
        'low_stock': low_stock
    })

def dish_list(request):
    dishes = Dish.objects.all()
    return render(request, 'restaurant/dish_list.html', {'dishes': dishes})

def order_list(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, 'restaurant/order_list.html', {'orders': orders})

def create_order(request):
    if request.method == 'POST':
        table_id = request.POST.get('table')
        waiter_id = request.POST.get('waiter')
        
        order = Order.objects.create(
            table_id=table_id,
            waiter_id=waiter_id
        )
        
        # Добавление блюд
        dish_ids = request.POST.getlist('dishes')
        quantities = request.POST.getlist('quantities')
        
        for dish_id, quantity in zip(dish_ids, quantities):
            if quantity and int(quantity) > 0:
                OrderItem.objects.create(
                    order=order,
                    dish_id=dish_id,
                    quantity=quantity
                )
        
        return redirect('order_list')
    
    tables = RestaurantTable.objects.all()
    waiters = Employee.objects.filter(role='waiter')
    dishes = Dish.objects.all()
    
    return render(request, 'restaurant/create_order.html', {
        'tables': tables,
        'waiters': waiters,
        'dishes': dishes
    })

def search(request):
    query = request.GET.get('q', '')
    results = {}
    
    if query:
        results['employees'] = Employee.objects.filter(
            Q(full_name__icontains=query) | 
            Q(passport__icontains=query)
        )
        results['dishes'] = Dish.objects.filter(name__icontains=query)
        results['ingredients'] = Ingredient.objects.filter(name__icontains=query)
        results['orders'] = Order.objects.filter(table__table_number__icontains=query)
    
    return render(request, 'restaurant/search.html', {'results': results, 'query': query})