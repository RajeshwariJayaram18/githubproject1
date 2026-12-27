# inheritance

class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

d1 = Dog()
d1.eat()
d1.bark()

#multiple inheritance

class Grandfather:
    def house(self):
        print("Grandfather owns a house")

class Father(Grandfather):
    def car(self):
        print("Father owns a car")

class Son(Father):
    def bike(self):
        print("Son owns a bike")

s1 = Son()

s1.house()
s1.car()
s1.bike()

# Hierarchical inheritance

class Animal:
    def eat(self):
        print("Animals can eat")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Cat(Animal):
    def sound(self):
        print("Cat is meowing")

d1 = Dog()
c1 = Cat()

d1.eat()
d1.bark()

c1.eat()
c1.sound()

# Hybrid inheritance
class Person:
    def display_person(self):
        print("This is a person")

class Student(Person):
    def study(self):
        print("Student is studying")

class Employee(Person):
    def work(self):
        print("Employee is working")

class Intern(Student, Employee):
    def training(self):
        print("Intern is attending training")

i1 = Intern()

i1.display_person()
i1.study()
i1.work()
i1.training()

