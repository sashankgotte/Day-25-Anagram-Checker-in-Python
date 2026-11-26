
# Day 25: Anagram Checker

a = input("Enter first string: ").replace(" ", "").lower()
b = input("Enter second string: ").replace(" ", "").lower()

if sorted(a) == sorted(b):
    print("Anagram")
else:
    print("Not Anagram")
