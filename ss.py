'''
numbers = [10, 20, 30, 20 ]
unique = list(set(numbers))
print(unique)

# palindrome
num = 121
if str(num) == str(num)[::-1]:
    print("Palindrome number")
else:
    print("not palindrome")

from abc import ABC, abstractmethod
class Notification(ABC):

    @abstractmethod
    def send(self):
        pass

class Email(Notification):
    def send(self):
        print("Email sent successfuly")

e1 = Email()
e1.send()

# 2.
from abc import ABC, abstractmethod
class Food(ABC):

    @classmethod
    @abstractmethod
    def prepare(self):
        pass

class Pizza(Food):

    @classmethod
    def prepare(self):
        print("preparing Pizza")

p1 = Pizza()
p1.prepare()

# 3.
from abc import ABC, abstractmethod

class Login(ABC):

    @abstractmethod
    def authentication(self):
        pass

class UserLogin(Login):

    def authentication(self):
        print("User authenticated")

u1 = UserLogin()
u1.authentication()

# 4.
from abc import ABC, abstractmethod
class Database(ABC):

    @abstractmethod
    def connect(self):
        pass

class MySQL(Database):

    def connect(self):
        print("MySQL connected")

d1 = MySQL()
d1.connect()

# 5. 
from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod

    def generate(self):
        pass

class PDFReport(Report):
    def generate(self):
        print("PDF report generated")

r1 = PDFReport()
r1.generate()

# inheritance
class Parent:
    def show(self):
        print("This is parent class")

class Child(Parent):
    pass

obj = Child()
obj.show()

# 1.
class Parent:
    def __init__(self):
        self.name = "Shubhangi"

    def display(self):
        print("Name:", self.name)

class Child(Parent):
    def show(self):
        print("Child class method")

c1 = Child()
c1.display()
c1.show()

# loops 
#1.
for i in range(1, 6):
    print(i)

#2.
for i in range(1, 11):
    if i % 2 == 0:
        print(i)

#3.wl
i = 1

while i <= 5:
    print(i)
    i += 1

# 4.
for i in range(2, 11, 2):
    print(i)

# 5. 
total = 0 
for i in range(1, 6):
    total = total + i

print(total)

# 6.
n = 5
for i in range(1, 11):
    print(n, "x", i, "=", n*i)

# 7.
for i in range(5, 0, -1):
    print(i)


day = int(input("enter a day number:"))
match day:
    case 1 | 2 | 3:
        print("monday")
    case 4 | 5:
        print("tuesday")
    case 6 | 7:
        print("wenesday")
    case _:  
        print("Invalid day")

n = int(input("Enter number of terms:"))
a = 0
b = 1
for i in range(n):
    print(a, end = "")
    a, b = b, a + b

num = [10, 45, 20, 89, 32]
largest = num[0]
for i in num:
    if i > largest:
        largest = i
        print("Largest:", largest)

num = [10, 15, 20, 25, 30, 35]
even = []
odd = []
for i in num:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
        print("Even number:", even)
        print("Odd number:", odd)

num = [10, 20, 10, 30, 20, 40]
result = []
for i in num:
    if i not in result:
        result.append(i)
        print(result)

# Python Mini Projects
# 1. Simple Calculator
a = int(input("First Number:"))
b = int(input("Second Number:"))

print("Add =", a + b)
print("Subtract =", a - b)
print("Multiply =", a * b)
print("Divide =", a / b)

# 2. Number Guessing Game
import random
number = random.randint(1, 10)
guess = int(input("Guess a number:"))

if guess == number:
    print("You Win!")
else:
    print("Try Again!")'''

# 3. Password Generator
import random
import string

password = ''.join(
    random.choice(
        string.ascii_letters + string.digits
    ) for i in range(8)
)

print(password)

# 4. To-Do List App
tasks = []
task = input("enter task:")
task.append(task)

print("your tasks:")
for  t in tasks:
    print("-", t)

# 5. Weather Checker
temp = int(input("enter temperature (c):"))
if temp < 15:
    print("it's pleasant!")
else:
    print("it's hot!")

# 6. Email Sender
sender = "your_"






