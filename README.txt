# Day 25 – Anagram Checker in Python

## Description
This Python program checks whether two strings are anagrams or not by comparing their sorted characters.

## Concepts Used
- Python Strings
- User Input
- `replace()` Method
- `lower()` Method
- `sorted()` Function
- If-Else Condition

## Program
```python
a = input("Enter first string: ").replace(" ", "").lower()
b = input("Enter second string: ").replace(" ", "").lower()

if sorted(a) == sorted(b):
    print("Anagram")
else:
    print("Not Anagram")
```

## Sample Output
```text
Enter first string: listen
Enter second string: silent
Anagram
```

## What I Learned
- How to compare two strings.
- How to remove spaces from strings.
- How to convert strings into lowercase.
- How to use the sorted() function.
- How to check anagrams using if-else conditions.

## Day 25 Completed Successfully! 🚀

#Python #PythonProgramming #100DaysOfCode #Day25 #Coding #Anagram