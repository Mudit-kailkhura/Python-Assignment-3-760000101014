# Q37. Write a program to find the second-largest element in a list.
numbers = [12, 45, 7, 89, 45, 33, 89]
unique = sorted(set(numbers))
print("Second largest element:", unique[-2])
