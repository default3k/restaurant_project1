from django.db import models

class Supplier(models.Model):
    name = models.CharField(max_length=200)
    contact_info = models.TextField()

    def __str__(self):
        return self.name

class Employee(models.Model):
    ROLE_CHOICES = [
        ('cook', 'Повар'),
        ('waiter', 'Официант'),
    ]
    
    full_name = models.CharField(max_length=200)
    passport = models.CharField(max_length=50, unique=True)
    position = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return self.full_name

class RestaurantTable(models.Model):
    table_number = models.IntegerField(unique=True)
    waiter = models.ForeignKey(Employee, on_delete=models.SET_NULL, 
                               null=True, limit_choices_to={'role': 'waiter'})

    def __str__(self):
        return f"Стол №{self.table_number}"

class Ingredient(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    current_stock = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    min_required = models.DecimalField(max_digits=10, decimal_places=3)
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    unit = models.CharField(max_length=20, default='кг')

    def __str__(self):
        return self.name

class Dish(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    chef = models.ForeignKey(Employee, on_delete=models.CASCADE,
                            limit_choices_to={'role': 'cook'})
    ingredients = models.ManyToManyField(Ingredient, through='DishIngredient')

    def __str__(self):
        return self.name

class DishIngredient(models.Model):
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    ingredient = models.ForeignKey(Ingredient, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=3)

    class Meta:
        unique_together = ['dish', 'ingredient']

class Order(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('cooking', 'Готовится'),
        ('ready', 'Готов'),
        ('paid', 'Оплачен'),
    ]
    
    table = models.ForeignKey(RestaurantTable, on_delete=models.CASCADE)
    waiter = models.ForeignKey(Employee, on_delete=models.CASCADE,
                              limit_choices_to={'role': 'waiter'})
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    dishes = models.ManyToManyField(Dish, through='OrderItem')

    def total_price(self):
        total = 0
        for item in self.orderitem_set.all():
            total += item.dish_price() * item.quantity
        return total

    def __str__(self):
        return f"Заказ #{self.id} - Стол {self.table.table_number}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    status = models.CharField(max_length=20, default='waiting')

    def dish_price(self):
        # Расчет стоимости блюда на основе ингредиентов
        price = 0
        for di in self.dish.dishingredient_set.all():
            price += di.ingredient.price_per_unit * di.amount
        return price * 1.3  # Наценка 30%

    def __str__(self):
        return f"{self.dish.name} x{self.quantity}"