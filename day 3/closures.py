
#Closure with a name
def outer_func():
    name = "Vishal"

    def inner_func():
        print("Hello", name)

    return inner_func

my_func = outer_func()
my_func()

#Closure with multiplication

def outer_func(x):

    def inner_func(y):
        return x * y

    return inner_func

multiply = outer_func(5)

print(multiply(2))
print(multiply(3))
print(multiply(4))

