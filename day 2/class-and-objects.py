class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)

s1 = Student("Arun", 21, "CSE")
s2 = Student("Priya", 20, "ECE")

s1.display()
s2.display()

# calculator using class

class Calculator:
    def add(self, a, b):
        print("Addition:", a + b)

    def subtract(self, a, b):
        print("Subtraction:", a - b)

    def multiply(self, a, b):
        print("Multiplication:", a * b)

    def divide(self, a, b):
        if b != 0:
            print("Division:", a / b)
        else:
            print("Cannot divide by zero")

c1 = Calculator()

c1.add(10, 5)
c1.subtract(10, 5)
c1.multiply(10, 5)
c1.divide(10, 5)


#Understand self and __init__()

class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

p1 = Person("Arun")
p2 = Person("Priya")

p1.display()
p2.display()