# Q13. Write a program to check whether a given string starts and ends with a particular character.
s = input("Enter a string: ")
ch = input("Enter a character: ")
if s.startswith(ch):
    print("String starts with", ch)
else:
    print("String does not start with", ch)
if s.endswith(ch):
    print("String ends with", ch)
else:
    print("String does not end with", ch)
