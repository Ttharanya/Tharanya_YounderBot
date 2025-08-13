'''Write a program to show a list of numbers from 1 to n with one missing, find the missing number'''
def find_missing_number(lst, n):
    total = n * (n + 1) // 2
    sum_of_list = sum(lst)
    return total - sum_of_list  
print(find_missing_number(eval(input("Enter a list of numbers: ")), int(input("Enter the value of n: "))))
