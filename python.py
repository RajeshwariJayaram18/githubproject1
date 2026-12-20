# Variables and Data Types

name = "Rajeshwari"
age = 21
print("Name:", name)
print("Age:", age)
print(type(name))
print(type(age))

# Operators

a = 10
b = 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# strings

name = "Rajeshwari"
print("Name:", name)
print("Length of name:", len(name))

# Lists

#1.Creating a list

fruits = ["Apple", "Mango", "Orange", "Banana"]
print(fruits)

#2.adding elements

fruits = ["Apple", "Mango", "Orange"]
fruits.append("Banana")
print(fruits)

#3.removing elements

fruits = ["Apple", "Mango", "Orange"]
fruits.remove("Mango")
print(fruits)

# Tuples & Sets

fruits = ("apple", "banana", "cherry")
print("Fruits:", fruits)
print("Length of fruits:", len(fruits))

# Dictionaries

#1.Creating a dictionary

student = {
    "name": "Ravi",
    "age": 21,
    "course": "Python"
}
print(student)

#2.Accessing dictionary 

student = {
    "name": "Ravi",
    "age": 21,
    "course": "Python"
}
print(student["name"])
print(student["age"])
print(student["course"])

#3.addding dictionaries

student = {
    "name": "Ravi",
    "age": 21
}
student["city"] = "Chennai"
print(student)

#4.updating dictionaries

student = {
    "name": "Ravi",
    "age": 21
}
student["age"] = 22
print(student)

#5.deleting dictionaries
student = {
    "name": "Ravi",
    "age": 21,
    "city": "Chennai"
}
student.pop("age")
print(student)

# conditional statements

x = 10
if x > 5:
    print("x is greater than 5")
elif x == 5:
    print("x is equal to 5")
else:
    print("x is less than 5")

# loops
#1.for loop
for i in range(1,7):
    print(i)

#2.while loop

i = 1
while i < 10:
    print(i)
    i += 1

# functions

#1.function with arguments

def add(a, b):
    print("Addition:", a + b)

add(10, 20)

#2.function with return value

def multiply(a, b):
    return a * b

result = multiply(5, 4)

print(result)


#3.function with default arguments

def student(name, age=21):
    print("Name:", name)
    print("Age:", age)

student("Mukesh")
student("Rajeshwari", 22)

#4.function without arguments

def welcome():
    print("Welcome to Python")

welcome()



#comprehensions
#1.Square of numbers

squares = [x**2 for x in range(1,6)]
print(squares) 

# 2. Print even numbers

even = [i for i in range(1, 11) if i % 2 == 0]
print(even)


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

# 1.math module

import math
print(math.sqrt(25))
print(math.pow(2, 3))
print(math.factorial(5))

# 2.random module

import random
print(random.randint(1, 10))
print(random.choice(["Apple", "Mango", "Orange"]))

# 3.datetime module

import datetime
print(datetime.date.today())
print(datetime.datetime.now())


# 4.pandas module

import pandas as pd
data = {
    "Name": ["Arun", "Ravi", "Priya"],
    "Age": [21, 22, 20]
}
df = pd.DataFrame(data)
print(df)

# 5.numpy module

import numpy as np
arr = np.array([10, 20, 30, 40])
print(arr)
print(arr + 5)
print(np.mean(arr))

# 6.matplotlib module

import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]
plt.plot(x, y)
plt.title("Simple Line Graph")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()



