# Create a File(w mode)
file = open("demo.txt", "w")
file.write("Hello Python")
file.close()

print("File created")

# Read a file(r mode)
file = open("demo.txt", "r")
data = file.read()
print(data)
file.close()

# Write data into a file
file = open("demo.txt", "w")
file.write("Name: Shubhangi\n")
file.write("Age: 20")
file.close()

# Append data(a mode)
file = open("demo.txt", "a")
file.write("\nCourse: Python")
file.close()

# Read one line(readline())
file = open("demo.txt", "r")
data = file.readable()
print(data)
file.close()

# Read all lines(readlines())
file = open("demo.txt", "r")
data = file.readlines()
print(data)
file.close()

# Read file using a loop
file = open("demo.txt", "r")
for line in file:
    print(line)
file.close()

# Use with statement
with open("demo.txt", "r") as file:
    data = file.read()
    print(data)

# Count characters in a file
with open("demo.txt", "r") as file:
    data = file.read()
    print("Characters:", len(data))
    
