# Q14. Write a program to remove leading and trailing spaces from a string.
s = input("Enter a string with extra spaces: ")
print("Before:", "[" + s + "]")
print("After :", "[" + s.strip() + "]")
