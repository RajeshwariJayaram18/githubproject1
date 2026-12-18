# Variables and Data Types

name = "Rajeshwari"
age = 21
print("Name:", name)
print("Age:", age)
print(type(name))
print(type(age))

# Operators

a=10
b=5
print("Addition:", a+b)
print("Subtraction:", a-b)

# strings

name = "Rajeshwari"
print("Name:", name)
print("Length of name:", len(name))

# Lists

fruits = ["apple", "banana", "cherry"]
print("Fruits:", fruits)
print("Length of fruits:", len(fruits))

# Tuples & Sets

fruits = ("apple", "banana", "cherry")
print("Fruits:", fruits)
print("Length of fruits:", len(fruits))

# Dictionaries

person = {"name": "Rajeshwari", "age": 21, "city": "Hyderabad"}
print("Person:", person)
print("Length of person:", len(person))

# conditional statements

x = 10
if x > 5:
    print("x is greater than 5")
elif x == 5:
    print("x is equal to 5")
else:
    print("x is less than 5")

# loops

for i in range(5):
    print(i)

while i < 10:
    print(i)
    i += 1

# functions

def greet(Rajeshwari):
    return "Hello, " + Rajeshwari + "!"
print(greet("Rajeshwari"))

#comprehensions

squares = [x**2 for x in range(10)]
print(squares)

#file handling

with open("file.txt", "r") as file:
    print(file.read())

# exception handling

try:
    result = 10 / 0 
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("Execution completed.")

# modules & libraries

import math
print(math.sqrt(16))
import random
print(random.randint(1, 10))    



