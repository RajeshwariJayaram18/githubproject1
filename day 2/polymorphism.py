class Student:
    def details(self):
        print("I am a student")

class Teacher:
    def details(self):
        print("I am a teacher")

class Doctor:
    def details(self):
        print("I am a doctor")

people = [Student(), Teacher(), Doctor()]

for person in people:
    person.details()


  