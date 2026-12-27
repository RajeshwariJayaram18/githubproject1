#data classes

from dataclasses import dataclass
@dataclass
class Person:
    name: str
    age: int
    city: str
p1 = Person("Rajeshwari", 21, "Hyderabad")
print(p1)

# Student details

from dataclasses import dataclass

@dataclass
class Student:
    name: str
    roll_no: int
    department: str

s1 = Student("Rajeshwari", 101, "CSE")

print(s1)

# comparing two objects

from dataclasses import dataclass

@dataclass
class Person:
    name: str
    age: int

p1 = Person("Arun", 21)
p2 = Person("Arun", 21)
p3 = Person("Vijay", 22)

print(p1 == p2)
print(p1 == p3)
