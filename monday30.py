# Practise session
# 1. Coffee Shop Cup

class Coffee_Shop:
    def __init__(self, drink_name, size):
        self.drink_name = drink_name
        self.size = size

    def describe(self):
        return self.drink_name, self.size

c1 = Coffee_Shop("Large", "Latte")
print(c1.describe())

# Library Book

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.checked_out = self.checked_out = False

    def checked_out(self):
        self.is_checked_out = True
        print("Book checked out")

    def return_book(self):
        self.is_checked_out = False
        print("Book returned")

b1 = Book("Python", "SQL")
print(b1.is_checked_out)

b1.checkout()
print(b1.is_checked_out)

b1.retrun_book()
print(b1.is_checked_out)


# 3. Pet Feeder

class PetFeeder:
    def __init__(self, pet_name):
        self.pet_name = pet_name
        self.meals_fed = 0

    def feed(self):
        self.meals_fed += 1
        return self.meals_fed
p1 = PetFeeder("Tommy")
print(p1.feed())
print(p1.feed())
print(p1.feed())


# 4. Smart Thermostat

class Thermostate:
    def __init__(self, room_name, temperature):
        self.room_name = room_name
        self.temperature = temperature

    def raise_temp(self, amount):
        self.temperature += amount
        print("Temperature:", self.temperature)

    def lower_temp(self, amount):
        self.temperature -= amount
        print("Temperature:", self.temperature)

t1 = Thermostate("Bedroom", 25)
t1.raise_temp(5)
t1.lower_temp(3)


# 5. Shopping Cart Counter

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name):
        self.items.append(name)
        print(name, "added")

    def item_count(self):
        return len(self.items)

cart = ShoppingCart()
cart.add_item("Milk")
cart.add_item("Bread")
cart.add_item("Rice")

print("Total items:", cart.item_count())








    
    
