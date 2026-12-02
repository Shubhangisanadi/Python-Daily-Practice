# Exception handling
# 1.zeroDivisionError
try:
    a = 10
    b = 0
    print(a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")

# valueError
try:
    num = int("hello")
    print(num)
except ValueError:
    print("Invalid value")

# NameError
try:
    print(name)
except NameError:
    print("Variable is not defined")

# KeyError
try:
    student = {"name": "Rahul", "age": 20}
    print(student["city"])
except KeyError:
    print("Key not found")

# TypeError
try:
    a = 10
    b = "Hello"
    print(a + b)
except TypeError:
    print("Cannot add integer and string")

# Multiple Exceptions
try:
    a = int(input("Enter number:"))
    b = int(input("Enter divisor:"))
    print(a / b)
except ValueError:
    print("Please enter numbers only")
except ZeroDivisionError:
    print("Cannot divide by zero")

# try-except-else
try:
    num = int(input("Enter number:"))
except ValueError:
    print("Invalid input")
else:
    print("Your number is:", num)

# try-except-finally
try:
    num = 10 / 2
    print(num)
except ZeroDivisionError:
    print("Division error")
finally:
    print("Program completed")

# Raise Exception
try:
    age = 15
    if age < 18:
        raise ValueError("Age must be 18 or above")
    print("Eligible")
except ValueError as e:
    print(e)


