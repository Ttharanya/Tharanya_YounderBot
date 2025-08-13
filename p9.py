'''Write a Python program to find the second largest number in a list.'''
list=eval(input("Enter a list of numbers: "))
ordered=sorted(list,reverse=True)
print(ordered[1])
