# public

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Arun", 21)

print(s1.name)
print(s1.age)

# private

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def display(self):
        print("Balance:", self.__balance)

b1 = BankAccount(5000)

b1.display()

# protected

class Employee:
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary

    def display(self):
        print("Name:", self._name)
        print("Salary:", self._salary)

e1 = Employee("Ravi", 30000)

e1.display()

# Protected-style variables can still be accesse  d
print(e1._name)