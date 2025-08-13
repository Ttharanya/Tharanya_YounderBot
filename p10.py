s=input()
count=0
for ele in s:
    if ele in 'aeiouAEIOU':
        count+=1
print(count)