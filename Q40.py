# Q40. Write a program to find common elements between two lists.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = []
for n in list1:
    if n in list2:
        common.append(n)
print("Common elements:", common)
