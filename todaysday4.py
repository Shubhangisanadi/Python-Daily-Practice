# Student Management Application

class Student:
    def __init__(self, sid, name, age, marks):
        self.sid = sid
        self.name = name
        self.age = age
        self.marks = marks

class StudentManagement:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for s in self.students:
            print(s.sid, s.name, s.age, s.marks)

    def search_student(self, sid):
        for s in self.students:
            if s.sid == sid:
                print(s.name, s.age, s.marks)
                return
        print("Student not found")

    def highest_marks(self):
        if self.students:
            top = max(self.students, key=lambda s: s.marks)
            print("Topper:", top.name, top.marks)

    def average_marks(self):
        if self.students:
            avg = sum(s.marks for s in self.students) / len(self.students)
            print("Average:", avg)

sm = StudentManagement()
sm.add_student(Student(1, "Rahul", 20, 85))
sm.add_student(Student(2, "Priya", 21, 95))

sm.display_students()
sm.search_student(1)
sm.highest_marks()
sm.average_marks()


# Bank Account

class Account:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(("Deposit", amount))
            print("Amount deposited")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            self.history.append(("Withdraw", amount))
            print("Withdrawal successful")

    def check_balance(self):
        print("Balance:", self.balance)

    def transaction_history(self):
        for transaction in self.history:
            print(transaction)

accounts = {}

acc = Account(101, "Rahul", 5000)
accounts[acc.acc_no] = acc

acc.deposit(2000)
acc.withdraw(1000)
acc.check_balance()
acc.transaction_history()

# Library management system

class Book:
    def __init__(self, bid, title, author):
        self.bid = bid
        self.title = title
        self.author = author
        self.issued = False

class Library:
    def __init__(self):
        self.books = []
        self.issued_books = set()

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for b in self.books:
            if not b.issued:
                print(b.bid, b.title, b.author)

    def issue_book(self, bid):
        for b in self.books:
            if b.bid == bid and not b.issued:
                b.issued = True
                self.issued_books.add(bid)
                print("Book issued")
                return
        print("Book unavailable")

    def return_book(self, bid):
        for b in self.books:
            if b.bid == bid and b.issued:
                b.issued = False
                self.issued_books.discard(bid)
                print("Book returned")
                return
        print("Invalid book ID")

    def search_book(self, keyword):
        for b in self.books:
            if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower():
                print(b.bid, b.title, b.author)

    def count_books(self):
        print("Available:", len(self.books) - len(self.issued_books))
        print("Issued:", len(self.issued_books))

lib = Library()
lib.add_book(Book(1, "Python", "Guido"))
lib.add_book(Book(2, "Java", "James"))

lib.display_books()
lib.issue_book(1)
lib.search_book("Python")
lib.count_books()

# Employee management system

class Employee:
    def __init__(self, eid, name, department, salary):
        self.eid = eid
        self.name = name
        self.department = department
        self.salary = salary

class EmployeeManagement:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def search_employee(self, eid):
        for e in self.employees:
            if e.eid == eid:
                print(e.name, e.department, e.salary)
                return
        print("Employee not found")

    def department_wise(self):
        departments = {}
        for e in self.employees:
            departments.setdefault(e.department, []).append(e.name)

        for dept, names in departments.items():
            print(dept, names)

    def highest_salary(self):
        if self.employees:
            top = max(self.employees, key=lambda e: e.salary)
            print("Highest paid:", top.name, top.salary)

    def average_salary(self):
        if self.employees:
            print(sum(e.salary for e in self.employees) / len(self.employees))

em = EmployeeManagement()
em.add_employee(Employee(1, "Rahul", "IT", 50000))
em.add_employee(Employee(2, "Priya", "HR", 60000))

em.search_employee(1)
em.department_wise()
em.highest_salary()
em.average_salary()

# Shopping cart application

class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity):
        if quantity > 0:
            if product.pid in self.cart:
                self.cart[product.pid] = (
                    product, self.cart[product.pid][1] + quantity
                )
            else:
                self.cart[product.pid] = (product, quantity)

    def remove_product(self, pid):
        self.cart.pop(pid, None)

    def update_quantity(self, pid, quantity):
        if pid in self.cart:
            if quantity <= 0:
                self.remove_product(pid)
            else:
                product, old_qty = self.cart[pid]
                self.cart[pid] = (product, quantity)

    def total_bill(self):
        total = sum(p.price * q for p, q in self.cart.values())
        discount = total * 0.10 if total > 5000 else 0
        final = total - discount

        print("Total:", total)
        print("Discount:", discount)
        print("Final Bill:", final)

    def invoice(self):
        for p, q in self.cart.values():
            print(p.name, p.price, q, p.price * q)
        self.total_bill()

cart = ShoppingCart()
cart.add_product(Product(1, "Laptop", 45000), 1)
cart.add_product(Product(2, "Mouse", 500), 2)
cart.invoice()

# Hospital management system

class Patient:
    def __init__(self, pid, name, age, disease):
        self.pid = pid
        self.name = name
        self.age = age
        self.disease = disease
        self.doctor = None

class Doctor:
    def __init__(self, did, name, specialization):
        self.did = did
        self.name = name
        self.specialization = specialization

class Hospital:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.diseases = set()

    def register_patient(self, patient):
        self.patients[patient.pid] = patient
        self.diseases.add(patient.disease)

    def add_doctor(self, doctor):
        self.doctors[doctor.did] = doctor

    def search_patient(self, pid):
        if pid in self.patients:
            p = self.patients[pid]
            print(p.name, p.age, p.disease)
        else:
            print("Patient not found")

    def display_by_disease(self, disease):
        for p in self.patients.values():
            if p.disease.lower() == disease.lower():
                print(p.name, p.age)

    def assign_doctor(self, pid, did):
        if pid in self.patients and did in self.doctors:
            self.patients[pid].doctor = self.doctors[did]
            print("Doctor assigned")
        else:
            print("Invalid patient or doctor ID")

h = Hospital()
h.register_patient(Patient(1, "Rahul", 25, "Fever"))
h.add_doctor(Doctor(101, "Dr. Sharma", "General"))
h.assign_doctor(1, 101)
h.search_patient(1)

# Movie Ticket Booking system

class Movie:
    def __init__(self, name, seats, price):
        self.name = name
        self.available_seats = set(range(1, seats + 1))
        self.price = price
        self.bookings = {}

    def display_seats(self):
        print("Available seats:", sorted(self.available_seats))

    def book_tickets(self, booking_id, seats):
        if booking_id in self.bookings:
            print("Booking ID already exists")
        elif len(seats) != len(set(seats)):
            print("Duplicate seat numbers")
        elif all(s in self.available_seats for s in seats) and seats:
            self.available_seats.difference_update(seats)
            self.bookings[booking_id] = tuple(seats)
            print("Booking successful")
            print("Total:", len(seats) * self.price)
        else:
            print("Seats unavailable")

    def cancel_tickets(self, booking_id):
        if booking_id in self.bookings:
            self.available_seats.update(self.bookings.pop(booking_id))
            print("Booking cancelled")
        else:
            print("Booking not found")

movie = Movie("Avengers", 10, 200)
movie.display_seats()
movie.book_tickets(101, [1, 2])
movie.display_seats()
movie.cancel_tickets(101)
movie.display_seats()

# Online examination system

class Question:
    def __init__(self, question, options, answer):
        self.question = question
        self.options = options
        self.answer = answer

class Student:
    def __init__(self, name):
        self.name = name
        self.answers = {}

class Examination:
    def __init__(self):
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def display_questions(self):
        for i, q in enumerate(self.questions, 1):
            print(i, q.question)
            for option in q.options:
                print(option)

    def evaluate(self, student):
        score = 0

        for i, q in enumerate(self.questions, 1):
            answer = student.answers.get(i)
            if answer == q.answer:
                score += 1
                print(i, "Correct")
            else:
                print(i, "Incorrect. Correct answer:", q.answer)

        print("Student:", student.name)
        print("Final Score:", score, "/", len(self.questions))

exam = Examination()
exam.add_question(Question("Capital of India?", ("Delhi", "Mumbai", "Pune"), "Delhi"))
exam.add_question(Question("2 + 2?", ("3", "4", "5"), "4"))

student = Student("Rahul")
exam.display_questions()

student.answers = {1: "Delhi", 2: "4"}
exam.evaluate(student)


# contact book application

class Contact:
    def __init__(self, name, mobile, email):
        self.name = name
        self.mobile = mobile
        self.email = email

class ContactBook:
    def __init__(self):
        self.contacts = {}
        self.mobile_numbers = set()

    def add_contact(self, contact):
        if contact.mobile in self.mobile_numbers:
            print("Duplicate mobile number")
        else:
            self.contacts[contact.mobile] = contact
            self.mobile_numbers.add(contact.mobile)
            print("Contact added")

    def update_contact(self, mobile, name, email):
        if mobile in self.contacts:
            self.contacts[mobile].name = name
            self.contacts[mobile].email = email
            print("Contact updated")
        else:
            print("Contact not found")

    def delete_contact(self, mobile):
        if mobile in self.contacts:
            del self.contacts[mobile]
            self.mobile_numbers.remove(mobile)
            print("Contact deleted")

    def search_contact(self, name):
        for c in self.contacts.values():
            if name.lower() in c.name.lower():
                print(c.name, c.mobile, c.email)

    def display_contacts(self):
        for c in self.contacts.values():
            print(c.name, c.mobile, c.email)

book = ContactBook()
book.add_contact(Contact("Rahul", "9876543210", "rahul@gmail.com"))
book.add_contact(Contact("Priya", "9876543211", "priya@gmail.com"))

book.display_contacts()
book.search_contact("Rahul")
book.update_contact("9876543210", "Rahul Kumar", "new@gmail.com")
book.delete_contact("9876543211")

# restaurant billing system

class Contact:
    def __init__(self, name, mobile, email):
        self.name = name
        self.mobile = mobile
        self.email = email

class ContactBook:
    def __init__(self):
        self.contacts = {}
        self.mobile_numbers = set()

    def add_contact(self, contact):
        if contact.mobile in self.mobile_numbers:
            print("Duplicate mobile number")
        else:
            self.contacts[contact.mobile] = contact
            self.mobile_numbers.add(contact.mobile)
            print("Contact added")

    def update_contact(self, mobile, name, email):
        if mobile in self.contacts:
            self.contacts[mobile].name = name
            self.contacts[mobile].email = email
            print("Contact updated")
        else:
            print("Contact not found")

    def delete_contact(self, mobile):
        if mobile in self.contacts:
            del self.contacts[mobile]
            self.mobile_numbers.remove(mobile)
            print("Contact deleted")

    def search_contact(self, name):
        for c in self.contacts.values():
            if name.lower() in c.name.lower():
                print(c.name, c.mobile, c.email)

    def display_contacts(self):
        for c in self.contacts.values():
            print(c.name, c.mobile, c.email)

book = ContactBook()
book.add_contact(Contact("Rahul", "9876543210", "rahul@gmail.com"))
book.add_contact(Contact("Priya", "9876543211", "priya@gmail.com"))

book.display_contacts()
book.search_contact("Rahul")
book.update_contact("9876543210", "Rahul Kumar", "new@gmail.com")
book.delete_contact("9876543211")








            

    

