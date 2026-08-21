# File Handling Operations - Part 2

file = open("student.txt", "a")

file.write("Age: 14\n")
file.write("City: Delhi\n")

file.close()

file = open("student.txt", "r")

data = file.read()

print("Updated File Content:")
print(data)

file.close()