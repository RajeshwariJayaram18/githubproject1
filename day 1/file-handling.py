#file handling

# Read File

with open("file.txt", "r") as file:
    content = file.read()
print(content)

# Read First Line

with open("file.txt", "r") as file:
    print(file.readline())

# Read All Lines

with open("file.txt", "r") as file:
    lines = file.readlines()
print(lines)

# Read Line by Line

with open("file.txt", "r") as file:
    for line in file:
        print(line.strip())

 # Write File

with open("file.txt", "w") as file:
    file.write("Welcome to Python Programming")
print("File Written Successfully")


# Write Multiple Lines

with open("file.txt", "w") as file:
    file.write("Python\n")
    file.write("Java\n")
    file.write("SQL\n")
    file.write("HTML\n")

print("Data Saved Successfully")


