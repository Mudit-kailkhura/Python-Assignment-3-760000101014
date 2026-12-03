# Q20. Write a program to demonstrate string formatting using the format() method and f-strings.
name = "Mudit"
marks = 85.5
print("Name: {}, Marks: {}".format(name, marks))
print("Name: {0}, Marks: {1:.2f}".format(name, marks))
print(f"Name: {name}, Marks: {marks}")
print(f"Marks (2 decimal): {marks:.2f}")
