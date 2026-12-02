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
    print(i)'''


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

