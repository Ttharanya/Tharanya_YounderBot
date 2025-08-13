'''Write a Python function to find the most frequently occurring element in a list.'''
from collections import Counter
def most_frequent_element(lst):    
    count=Counter(lst)
    for k,v in count.items():
        if v == max(count.values()):
            return k
print(most_frequent_element(eval(input("Enter a list: "))))
