# Q32. Write a program to append five elements to an existing list.
numbers = [1, 2, 3]
print("Before:", numbers)
for i in range(4, 9):
    numbers.append(i)
print("After appending five elements:", numbers)
