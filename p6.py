'''Write a program to remove duplicates from a list while maintaining order.'''
def remove_duplicates(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
print(remove_duplicates(eval(input("Enter a list: "))))