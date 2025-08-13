'''Write a Python function to find the intersection (common elements) of two lists.'''
list1=eval(input("Enter first list: "))
list2=eval(input("Enter second list: "))
print(set(list1) & set(list2))