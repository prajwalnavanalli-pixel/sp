# 1. Employee Class
class Employee:
    def __init__(self, emp_id, name, age, department, salary, city):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary
        self.city = city

emp1 = Employee(101, "Rahul", 25, "HR", 50000, "Bangalore")
emp2 = Employee(102, "Anu", 28, "IT", 65000, "Mysore")
print(emp1.emp_id, emp1.name, emp1.department, emp1.salary)
print(emp2.emp_id, emp2.name, emp2.department, emp2.salary)


# 2. Student Class
class Student:
    def __init__(self, rollno, name, age, course, marks, college):
        self.rollno = rollno
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks
        self.college = college

s1 = Student(1, "Prajwal", 20, "BCA", 85, "ABC College")
s2 = Student(2, "Ravi", 21, "BSc", 90, "XYZ College")

print(s1.rollno, s1.name, s1.course, s1.marks)
print(s2.rollno, s2.name, s2.course, s2.marks)


# 3. Car Class
class Car:
    def __init__(self, brand, model, color, price, mileage, fuel_type):
        self.brand = brand
        self.model = model
        self.color = color
        self.price = price
        self.mileage = mileage
        self.fuel_type = fuel_type

c1 = Car("BMW", "X5", "Black", 9000000, 15, "Petrol")
c2 = Car("Tesla", "Model 3", "White", 6000000, 20, "Electric")

print(c1.brand, c1.model, c1.price)
print(c2.brand, c2.model, c2.price)


# 4. Mobile Class
class Mobile:
    def __init__(self, company, model, ram, storage, price, battery):
        self.company = company
        self.model = model
        self.ram = ram
        self.storage = storage
        self.price = price
        self.battery = battery

m1 = Mobile("Samsung", "S24", "8GB", "256GB", 70000, "5000mAh")
m2 = Mobile("Apple", "iPhone 15", "6GB", "128GB", 80000, "4500mAh")

print(m1.company, m1.model, m1.price)
print(m2.company, m2.model, m2.price)


# 5. Bank Account Class
class BankAccount:
    def __init__(self, acc_no, holder_name, bank_name, balance, branch, ifsc):
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.bank_name = bank_name
        self.balance = balance
        self.branch = branch
        self.ifsc = ifsc

a1 = BankAccount(1001, "Kiran", "SBI", 50000, "Bangalore", "SBIN000123")
a2 = BankAccount(1002, "Meena", "HDFC", 75000, "Mysore", "HDFC000456")

print(a1.acc_no, a1.holder_name, a1.balance)
print(a2.acc_no, a2.holder_name, a2.balance)