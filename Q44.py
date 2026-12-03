# Q44. Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
a = [1, 2, 3]
b = a            # direct assignment (both names point to the same list)
c = a.copy()     # copy() creates a new separate list
a.append(99)
print("a:", a)
print("b (direct assignment):", b)
print("c (copy):", c)
