# Q43. Write a program to find the index of a specified element in a list.
numbers = [10, 20, 30, 40, 50]
x = 30
if x in numbers:
    print("Index of", x, "is", numbers.index(x))
else:
    print(x, "not found in list")
