with open("myfile.txt") as f:
    read_data = f.read()
print(read_data)

#Reading a file

with open("myfile.txt", "r") as f:
    data = f.read()
print(data)

# writina a file

with open("myfile.txt", "w") as f:
    f.write("Hello Python")

print("File written successfully")

# appending data to a file

with open("myfile.txt", "a") as f:
    f.write("\nWelcome to Python")

print("Data added successfully")