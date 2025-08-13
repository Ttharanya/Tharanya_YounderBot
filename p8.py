'''8.	Write a Python function to generate all unique permutations of a list, including duplicate numbers.
Input: nums = [1,1,2] Output : [[1,1,2], [1,2,1], [2,1,1]]'''
from itertools import permutations
n=eval(input())
perm=permutations(n,len(n))
seen=set()
result=[]
for p in perm:
    if p not in seen:
        seen.add(p)
for ele in seen:
    lists=list(ele)
    result.append(lists)
print(sorted(result))