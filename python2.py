#class & objects

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is", self.name, "and I am", self.age, "years old.")

p1 = Person("Rajeshwari", 21)
p1.greet()

#constructors & self

class Student:

    def __init__(self):
        self.name = "Vishal"
        self.age = 21

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()
s1.display()

#instance vs class variables

class Student:
    school = "ABC School"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("School:", Student.school)
s1 = Student("Rajeshwari", 21)
s1.display()

#inheritance

# Inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is", self.name,
              "and I am", self.age, "years old.")


class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)


s1 = Student("Rajeshwari", 21, "A")
s1.greet()
s1.display()


# multiple inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is", self.name, "and I am", self.age, "years old.")

class Graduate:
    def __init__(self, degree):
        self.degree = degree

class Student(Person, Graduate):
    def __init__(self, name, age, grade, degree):
        Person.__init__(self, name, age)
        Graduate.__init__(self, degree)
        self.grade = grade

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Grade:", self.grade)
        print("Degree:", self.degree)

s1 = Student("Rajeshwari", 21, "A", "B.Tech")
s1.display()

#polymorphism

class Animal:
    def speak(self):
        print("The animal speaks")
class Dog(Animal):
    def speak(self):
        print("The dog barks")  
class Cat(Animal):
    def speak(self):
        print("The cat meows")
a = Animal()
d = Dog()
c = Cat()
a.speak()
d.speak()
c.speak()

#encapsulation

class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    def display(self):
        print("Name:", self._name)
        print("Age:", self._age)
p = Person("Rajeshwari", 21)
p.display()

#abstraction

class Shape:
    def __init__(self, name):
        self.name = name
    def area(self):
        pass
    def perimeter(self):
        pass
class Rectangle(Shape):
    def __init__(self, name, length, width):
        super().__init__(name)
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)
r = Rectangle("Rectangle", 5, 10)
print("Area:", r.area())
print("Perimeter:", r.perimeter())

#abstract 

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("The dog barks")
class Cat(Animal):
    def speak(self):
        print("The cat meows")

d = Dog() 
d.speak()
c = Cat()
c.speak()

#class & ststic methods 

class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    def display(self):
        print("Name:", self._name)
        print("Age:", self._age)
    @staticmethod
    def greet(name):
        print("Hello,", name)
p = Person("Rajeshwari", 21)
p.display()
Person.greet("Rajeshwari")

