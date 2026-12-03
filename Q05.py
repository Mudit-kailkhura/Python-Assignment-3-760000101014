# Q5. Write a program to check whether a given string is a palindrome.
s = input("Enter a string: ")
clean = s.lower().replace(" ", "")
rev = ""
for ch in clean:
    rev = ch + rev
if clean == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
