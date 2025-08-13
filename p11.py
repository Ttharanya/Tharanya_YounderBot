'''11.	Write a Python function to find the length of the longest contiguous subarray whose sum is ≤ K.
arr = [3, 1, 2, 1, 4, 5]
K = 7
Output: 4'''
arr=eval(input("Enter the array: "))
k=int(input())
from itertools import combinations
counts=[]
for i in range(1,len(arr)+1):
    comb=combinations(arr,i)
    for j in comb: 
        if(sum(j)<=k):
            counts.append(len(j))
print(max(counts) if counts else 0) 
            
