# Square of a Number

def square(num):
    return num * num

result = square(5)
print("Square:", result)

# Cube of a Number

def cube(num):
    return num ** 3

print("Cube:", cube(3))

# Even or Odd

def check_number(num):
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

check_number(10)
check_number(7)

# Largest Number

def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

result = largest(10, 25, 15)
print("Largest Number:", result)

# Factorial

def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact *= i

    return fact
print("Factorial:", factorial(5))

# Reverse String

def reverse_string(text):
    return text[::-1]
result = reverse_string("Python")
print("Reversed String:", result)
