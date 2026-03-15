file = open("data.txt", "w")
file.write("Hello Python\n")
file.write("File handling example.com")
file.close()

file = open("data.txt", "r")
print(file.read())
file.close()

file = open("data.txt", "a")
file.write("\nNew line added")
file.close()