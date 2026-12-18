#iterators

mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple)
print(next(myit)) 

#generators

def mygenerator():
  yield 1
  yield 2
  yield 3
mygen = mygenerator()
print(next(mygen))

#closures

def outer_func():
    message = "Hello"
    def inner_func():
        print(message)
    return inner_func 
my_func = outer_func()
my_func()

#decorators

def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper
@my_decorator
def say_whee():
    print("Whee!")
say_whee()

#decorators with arguments

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Something is happening before the function is called.")
        func(*args, **kwargs)
        print("Something is happening after the function is called.")
    return wrapper
@my_decorator
def say_whee():
    print("Whee!")
say_whee()

#context managers

with open("myfile.txt") as f:
    read_data = f.read()
print(read_data)

#data classes

from dataclasses import dataclass
@dataclass
class Person:
    name: str
    age: int
    city: str
p1 = Person("Rajeshwari", 21, "Hyderabad")
print(p1)
