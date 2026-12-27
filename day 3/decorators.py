# Decorators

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

# Decorators with arguments

def my_decorator(func):
    def wrapper(a, b):
        print("Addition started")
        func(a, b)
        print("Addition completed")
    return wrapper

@my_decorator
def add(a, b):
    print("Sum:", a + b)

add(10, 20)

