# Q38. Write a program to remove duplicate elements from a list.
numbers = [1, 2, 2, 3, 4, 4, 5, 1]
result = []
for n in numbers:
    if n not in result:
        result.append(n)
print("Original:", numbers)
print("Without duplicates:", result)
