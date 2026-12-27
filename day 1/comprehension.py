#comprehensions

# Cube of Numbers

cubes = [x**3 for x in range(1, 6)]
print("Cubes:", cubes)

# Print Odd Numbers

odd = [x for x in range(1, 21) if x % 2 != 0]
print("Odd Numbers:", odd)

# Multiply Each Number by 2

numbers = [1, 2, 3, 4, 5]
result = [x * 2 for x in numbers]
print("Result:", result)

# Uppercase Names

names = ["raj", "ravi", "mukesh", "priya"]
upper_names = [name.upper() for name in names]
print("Names:", upper_names)

# Positive Numbers

numbers = [-5, 10, -2, 20, -8, 30]
positive = [x for x in numbers if x > 0]
print("Positive Numbers:", positive)

# Word Length

words = ["Python", "Java", "SQL", "HTML"]
lengths = [len(word) for word in words]
print("Word Lengths:", lengths)
