'''14.	Write a Python function that sorts an array such that odd numbers are sorted in ascending order, while even numbers are sorted in descending order, maintaining their relative positions in separate groups.
Input: arr = [5, 8, 11, 6, 2, 1, 7] Output: [1, 5, 7, 11, 8, 6, 2]'''
def sort_odd_even(arr):
    odd_numbers = sorted([x for x in arr if x % 2 != 0])
    even_numbers = sorted([x for x in arr if x % 2 == 0], reverse=True)
    
    result = odd_numbers + even_numbers
            
    return result
print(sort_odd_even(eval(input("Enter an array: "))))