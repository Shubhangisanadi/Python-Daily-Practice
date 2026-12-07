'''
import threading
def morning():
    print("Good Morning")

def evening():
    print("Good evening")

s1 = threading.Thread(target=morning)
s2 = threading.Thread(target=evening)

s1.start()
s2.start()

s1.join()
s2.join()
print("Done!")

import threading
def hello():
    print("Hello from Thread")
t1 = threading.Thread(target=hello)
t1.start()
t1.join()
print("Program Completed!")

import threading
def one():
    for i in range(5):
        print("One is number")
        
        

def two():
    for i in range(5):
        print("Two is number")

k1 = threading.Thread(target=one)
k2 = threading.Thread(target=two)

k1.start()
k2.start()

k1.join()
k2.join()

import threading

def run():
    for i in range(2):
        print("Thread running!")

def out():
    for i in range(2):
        print("Display the output!")
u1 = threading.Thread(target=run)
u2 = threading.Thread(target=out)

u1.start()
u2.start()

u1.join()
u2.join()

# Thread with args
import threading
def addition(a, b):
    print("sum:", a, b)

y1 = threading.Thread(target=addition, args=(10, 20))
y1.start()
y1.join()

import threading
def addition(a, b):
    print("sum:", a + b)
h1 = threading.Thread(target=addition, args=(40,10))
h1.start()
h1.join()


import threading
import time
def coddy():
    for i in range(2):
        print("Code is running!")
        time.sleep(1)

def tech():
    for i in range(2):
        print("this is tech!")
        time.sleep(1)
r1 = threading.Thread(target=coddy)
r2 = threading.Thread(target=tech)
r1.start()
r2.start()

r1.join()
r2.join()

import threading
counter = 0
lock = threading.Lock()
def increment():
    global counter
    for i in range(10000):
        with lock:
            counter =+ 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()

t1.join()
t2.join()
print(counter)

import threading
def numbers():
    for i in range(1, 6):
        print(i)
t1 = threading.Thread(target=numbers)
t1.start()
t1.join()

# Threading with sleep
import threading
import time
def Morning():
    for i in range(3):
        print("Goog Morning!")
        time.sleep(2)
def Evening():
    for i in range(3):
        print("Good Evening!")
        time.sleep(2)

t1 = threading.Thread(target=Morning)
t2 = threading.Thread(target=Evening)

t1.start()
t2.start()

t1.join()
t2.join()

# threading with arguments
import threading

def student(name):
    print("Student Name:", name)

s1 = threading.Thread(target=student, args=("Shubhangi",))
s2 = threading.Thread(target=student, args=("Priya",))

s1.start()
s2.start()

s1.join()
s2.join()

# threading with class
import threading
class MyThread(threading.Thread):
    def run(self):
        print("Thread is running")

m1 = MyThread()
m2 = MyThread()
m1.start()
m2.start()

# thread name
import threading
def task():
    print(threading.current_thread().name)
t1 = threading.Thread(target=task, name="First Thread")
t2 = threading.Thread(target=task, name="Second Thread")

t1.start()
t2.start()

t1.join()
t2.join()'''

# Active Count
import threading
import time
def task():
    time.sleep(2)
t1 = threading.Thread(target=task)
t2 = threading.Thread(target=task)

t1.start()
t2.start()

print("Active Threads:", threading.active_count())

t1.join()
t2.join()

# Is Alive
import threading
import time
def task():
    time.sleep(2)
    print("Task completed")
t1 = threading.Thread(target=task)
t1.start()
print(t1.is_alive())
t1.join()
print(t1.is_alive())