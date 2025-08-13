'''1.	Write a Python program in function to check if there exists a subset in a given array of non-negative integers
 such that its sum is equal to a given value.
Input: arr = [3, 34, 4, 12, 5, 2], sum = 9  Output: True 
Input: arr = [3, 34, 4, 12, 5, 2], sum = 30 Output: False 
'''
from itertools import combinations
def find_combination(arr, target):
    Flag = False
    for i in range(len(arr)):
        comb = combinations(arr, i)
        for j in comb:  
            if sum(j) == target:
                Flag = True
    return Flag 
arr=eval(input())
target=int(input())
print(find_combination(arr, target))
