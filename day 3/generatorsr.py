# Generators

def mygenerator():
    yield 1
    yield 2
    yield 3

mygen = mygenerator()
print(next(mygen))


#generators using loop
def mygenerator():
    yield "Apple"
    yield "Banana"
    yield "Cherry"

for item in mygenerator():
    print(item)

