'''Write a program to show the two sorted lists, merge them into a single sorted list.'''
def merge_sorted_lists(list1, list2):
    return set(sorted(list1 + list2))

print(merge_sorted_lists(eval(input("Enter first sorted list: ")), eval(input("Enter second sorted list: "))))
