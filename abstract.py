# absract class ka syntax
from abc import ABC, abstractmethod

class Parent(ABC):
    @abstractmethod
    def show(self):
        pass

# 1.
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f"this shape has an area of {self.area()}"

class Reactagle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

rect = Reactagle(4, 5)
print(rect.area())
print(rect.describe()) 


# 2. 
from abc import ABC, abstractmethod

class Student(ABC):

    @abstractmethod
    def study(self):
        pass

    @abstractmethod
    def play(self):
        pass

class School(Student):

    def study(self):
        print("Student is studying")

    def play(self):
        print("Student is playing")

obj = School()
obj.study()
obj.play()

# abstract class with normal method
from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def salary(self):
        pass

    def company(self):
        print("working in IT company")

class Developer(Employee):
    def salary(self):
        print("Salary is 30000")

obj = Developer()
obj.salary()
obj.company()

        


        
        