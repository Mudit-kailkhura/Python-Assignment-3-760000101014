# Q49. Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
t = (10, 20, 30)
try:
    t[0] = 99
except TypeError as e:
    print("Error:", e)
new_t = (99,) + t[1:]
print("Original tuple:", t)
print("Modified tuple (using concatenation):", new_t)
