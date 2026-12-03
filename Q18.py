# Q18. Write a program to find the longest word in a given sentence using string operations.
sentence = input("Enter a sentence: ")
words = sentence.split()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
