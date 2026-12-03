# Q35. Write a program to sort a list in ascending and descending order.
numbers = [45, 12, 89, 3, 67, 25]
asc = sorted(numbers)
desc = sorted(numbers, reverse=True)
print("Original:", numbers)
print("Ascending:", asc)
print("Descending:", desc)
