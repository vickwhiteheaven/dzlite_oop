# -*- coding: utf-8 -*-
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
        
    def __str__(self):
       return f'Наименование товара: {self.name}, Цена товара: {self.price}'

class Customer:
    def __init__(self, name: str):
        self.name = name
        self.orders = []
        
    def add_order(self, order):
        self.orders.append(order)
        
    def __str__(self):
        orders_str = "\n  ".join(str(o) for o in self.orders)
        return f"Имя клиента: {self.name}\n  Заказы:\n  {orders_str}"

        

class Order:
    
    _total_orders = 0
    _all_orders = []
    
    def __init__(self, products, discount_type = None):
        self.products = products
        self.discount_type = discount_type
        Order._total_orders += 1
        Order._all_orders.append(self)
            
    def apply_discount(self, discount_type: str):
        self.discount_type = discount_type
    
    def final_price(self):
        base = sum(i.price for i in self.products)
        if self.discount_type == 'season':
            return Discount.season_discount(base)
        elif self.discount_type == 'promocode':
            return Discount.promocode_discount(base)
        elif self.discount_type == 'newyear':
            return Discount.newyear_discount(base)
        return base
    
    @classmethod
    def total_orders(cls):
        return cls._total_orders
    
    @classmethod
    def total_orders_price(cls):
        return sum(order.final_price() for order in cls._all_orders)
        
    def __str__(self):
        total = self.final_price()
        names = {'season': 'сезонная', 'promocode': 'по промокоду', 'newyear': 'новогодняя'}
        disc_name = names.get(self.discount_type)
        disc = f", применена скидка {disc_name}" if disc_name else "."
        products_list = ", ".join(p.name for p in self.products)
        return (f"Товаров в заказе: {len(self.products)} "
            f"({products_list}) "
            f"на общую сумму {total:.2f} рублей{disc}"
            )

        
            
class Discount:
    
    def __init__(self, description: str, discount_percent: int):
        self.description = description
        self.discount_percent = discount_percent
    
    @staticmethod    
    def calculate_discounted_price(price, discount):
        return price * (1 - discount.discount_percent / 100)
        
    @staticmethod
    def season_discount(price):
        discnt = Discount('season', 10)
        return Discount.calculate_discounted_price(price, discnt)
    
    @staticmethod
    def promocode_discount(price):
        discnt = Discount('promocode', 20)
        return Discount.calculate_discounted_price(price, discnt)
    
    @staticmethod
    def newyear_discount(price):
        discnt = Discount('newyear', 30)
        return Discount.calculate_discounted_price(price, discnt)
 
 
# тело программы:

# создаём товары:
product_1 = Product('Изолента синяя', 500)
product_2 = Product('Пассатижи серые',750)
product_3 = Product('Паяльник жёлтый', 2000)
product_4 = Product('Ноутбук чёрный', 10000)
product_5 = Product('Изолента красная', 30)

#создаём покупателей:
client_1 = Customer('Иван Петрович')
client_2 = Customer('Пётр Иванович')
client_3 = Customer('Петя Иванов')
client_4 = Customer('Ваня Петров')

# создаём заказы:
order_1 = Order([product_2, product_3])
order_2 = Order([product_4])
order_3 = Order([product_1, product_2, product_4, product_5])
order_4 = Order([product_3, product_4])

# Применяем скидки:
order_1.apply_discount('season')      # сезонная
order_2.apply_discount('promocode')      # по промокоду
order_3.apply_discount('newyear')    # новогодняя

# Добавляем заказы к покупателям
client_1.add_order(order_1)
client_2.add_order(order_3)
client_3.add_order(order_4)
client_4.add_order(order_2)

# Смотрим результаты:
print(f'Всего заказов: {Order.total_orders()}')
print(f'Общая сумма со скидками: {Order.total_orders_price():.2f} руб.')

print(order_1)
print(order_2)
print(order_3)
print(order_4)