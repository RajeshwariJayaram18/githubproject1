# Dictionary Length

student = {
    "name": "Ravi",
    "age": 21,
    "course": "Python",
    "city": "Chennai"
}
print("Total Items:", len(student))

# Dictionary Values

student = {
    "name": "Ravi",
    "age": 21,
    "course": "Python"
}

print("Values:", student.values())

# Dictionary Loop

student = {
    "name": "Ravi",
    "age": 21,
    "course": "Python"
}

for key, value in student.items():
    print(key, ":", value)# Update Dictionary

student = {
    "name": "Ravi",
    "age": 21
}

student.update({
    "age": 22,
    "city": "Chennai"
})

print(student)
# Clear Dictionary

student = {
    "name": "Ravi",
    "age": 21
}

student.clear()

print(student)