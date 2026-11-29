# oops practise questions

# 1. Student management System
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Student name:",self.name)
        print("Roll number:",self.roll_no)
        print("Marks:",self.marks)

s1 = Student("Shubhangi", 21, 85)
s2 = Student("Priya", 22, 80)

s1.display_details()
s2.display_details()

# 2. Bank Account
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print("deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            print("withdraw:", amount)
        else:
            print("insufficient amount")

    def display_balance(self):
        print("Account holder:", self.name)
        print("Balance:", self.__balance)

a1 = BankAccount("Shubhangi", 10000)
a1.deposit(200)
a1.withdraw(300)
a1.display_balance()    

# 3. Employee salary
class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_employee(self):
        print("Employee name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Employee salary:", self.salary)

class Manager(Employee):
    def __init__(self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department

    def display_Manager(self):
        self.display_employee()
        print("department:", self.department)

e1 = Manager("Shubhangi", 11, 5000, "IT")
e1.display_Manager()

# 4. Payment System
class CreditCard:
    def payment(self):
        print("Payment done using Credit Card")


class UPI:
    def payment(self):
        print("Payment done using UPI")


class NetBanking:
    def payment(self):
        print("Payment done using Net Banking")


# Creating objects
c1 = CreditCard()
u1 = UPI()
n1 = NetBanking()

# Calling same method using different objects
c1.payment()
u1.payment()
n1.payment()


# 5. Vehical Management
class Vehicle:
    def __init__(self, name, vehicle_type, price):
        self.name = name
        self.vehicle_type = vehicle_type
        self.price = price

class Car:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Bike:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Bus:
    def __init__(self, name, price):
        self.name = name
        self.price = price

# 6. Shape Calculator
from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        area = self.length * self.width
        print("Rectangle Area:", area)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = 3.14 * self.radius * self.radius
        print("Circle Area:", area)


# Creating objects
r1 = Rectangle(10, 5)
c1 = Circle(7)

r1.calculate_area()
c1.calculate_area()

# 7. Library Management
class Book:

    def __init__(self, book_name, author, price):
        self.book_name = book_name
        self.author = author
        self.price = price

    def display_book(self):
        print("Book Name:", self.book_name)
        print("Author:", self.author)
        print("Price:", self.price)

    def apply_discount(self, discount):
        self.price = self.price - discount
        print("Discounted Price:", self.price)


# Creating three objects

b1 = Book("Python", "John", 500)
b2 = Book("Java", "James", 600)
b3 = Book("SQL", "David", 400)

# First Book
b1.display_book()
b1.apply_discount(50)

print("----------------")

# Second Book
b2.display_book()
b2.apply_discount(100)

print("----------------")

# Third Book
b3.display_book()
b3.apply_discount(40)

# 8. Hospital Management
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    def display_doctor(self):
        self.display_person()
        print("Specialization:", self.specialization)


class Surgeon(Doctor):
    def __init__(self, name, age, specialization, experience):
        super().__init__(name, age, specialization)
        self.experience = experience

    def display_surgeon(self):
        self.display_doctor()
        print("Operation Experience:", self.experience, "years")


# Creating object
s1 = Surgeon("Rahul", 35, "Heart Surgeon", 8)

# Display information
s1.display_surgeon()

# 9. Employee access
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully")
        else:
            print("Invalid salary")

    def display_employee(self):
        print("Employee Name:", self.name)
        print("Salary:", self.get_salary())


class Developer(Employee):

    def __init__(self, name, salary, language):
        super().__init__(name, salary)
        self.language = language

    def display_developer(self):
        self.display_employee()
        print("Programming Language:", self.language)


# Creating object
d1 = Developer("Shubhangi", 30000, "Python")

# Display information
d1.display_developer()

# Update salary
d1.set_salary(40000)

# Display updated salary
print("Updated Salary:", d1.get_salary())

# 10. Food Oredr system
from abc import ABC, abstractmethod


class FoodOrder(ABC):

    def __init__(self, quantity, price):
        self.__quantity = quantity
        self.price = price

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, quantity):
        if quantity > 0:
            self.__quantity = quantity
        else:
            print("Invalid quantity")

    @abstractmethod
    def calculate_bill(self):
        pass


class PizzaOrder(FoodOrder):

    def calculate_bill(self):
        bill = self.get_quantity() * self.price
        print("Pizza Bill:", bill)


class BurgerOrder(FoodOrder):

    def calculate_bill(self):
        bill = self.get_quantity() * self.price
        print("Burger Bill:", bill)


# Creating objects

p1 = PizzaOrder(2, 250)
b1 = BurgerOrder(3, 100)

# Display final bill

p1.calculate_bill()
b1.calculate_bill()