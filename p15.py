'''15.	Write a program to print  a string, find the first non-repeating character.'''
from collections import Counter
s=input()
b=Counter(s)

for k,v in b.items():
    if v == 1:
        print(k)
        break