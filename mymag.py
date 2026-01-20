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
       return f'Имя клиента: {self.name}, Список заказов клиента: {self.orders}'
        

class Order:
    
    _total_orders = 0
    _all_orders = []
    
    def __init__(self, products):
        self.products = products
        self.discount = None
        Order._total_orders += 1
        Order._all_orders.append(self)
            
    def apply_discount(self, discount):
        self.discount = discount
    
    def final_price(self):
        base = sum(i.price for i in self.products)
        return Discount.calculate_discounted_price(base, self.discount) if self.discount else base
    
    @classmethod
    def total_orders(cls):
        return cls._total_orders
    
    @classmethod
    def total_orders_price(cls):
        return sum(order.final_price for order in cls._all_orders)
        
    def __str__(self):
       return f'Всего заказов: {Order._total_orders} на общую сумму: {Order.total_orders_price():.2f}'
        
            
class Discount:
    
    def __init__(self, description: str, discount_percent: int):
        self.description = description
        self.discount_percent = discount_percent
    
    @staticmethod    
    def calculate_discounted_price(price, discount):
        return price * (1 - discount.discount_percent / 100)
        
    @staticmethod
    def season_discount(price):
        discnt = Discount('сезонная', 10)
        return Discount.calculate_discounted_price(price, discnt)
    
    @staticmethod
    def promocode_discount(price):
        discnt = Discount('по промокоду', 20)
        return Discount.calculate_discounted_price(price, discnt)
    
    @staticmethod
    def newyear_discount(price):
        discnt = Discount('новогодняя', 30)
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

# Добавляем заказы к покупателям
client_1.add_order(order_1)
client_2.add_order(order_3)
client_3.add_order(order_4)
client_4.add_order(order_2)

# Применяем скидки:
order_1.apply_discount(Discount('сезонная', 10))
order_2.apply_discount(Discount('по промокоду', 20))
order_3.apply_discount(Discount('новогодняя', 30))

# Смотрим результаты:
print(f'Всего заказов: {Order.total_orders_count()}')
print(f'Общая сумма со скидками: {Order.total_orders_sum():.2f} руб.')

# Выводим информацию о клиентах
print(order_2)
# Выводим информацию о заказах
print(order_3)
# Выводим информацию о продуктах
print('Всего клиентов')