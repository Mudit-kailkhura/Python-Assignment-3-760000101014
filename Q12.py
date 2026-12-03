# Q12. Write a program to find the first and last occurrence of a character using string methods.
s = input("Enter a string: ")
ch = input("Enter the character to search: ")
first = s.find(ch)
last = s.rfind(ch)
if first == -1:
    print("Character not found")
else:
    print("First occurrence at index:", first)
    print("Last occurrence at index:", last)
