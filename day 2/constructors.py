#Default constructor

class Student:
    def __init__(self):
        self.name = "Mukesh"
        self.age = 21
        self.department = "CSE"

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)

s1 = Student()
s1.display()

#Parameterized constructor  

class Student:
    def __init__(self, name, age, mark):
        self.name = name
        self.age = age
        self.mark = mark

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Mark:", self.mark)

s1 = Student("Arun", 21, 85)
s2 = Student("Priya", 20, 95)

s1.display()
s2.display()

#update values

class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def update_mark(self, new_mark):
        self.mark = new_mark

    def display(self):
        print("Name:", self.name)
        print("Mark:", self.mark)

s1 = Student("Arun", 75)

s1.display()

s1.update_mark(95)

s1.display()