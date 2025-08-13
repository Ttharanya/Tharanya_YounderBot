'''Write a Python function to check whether a given number is prime.'''
def is_prime(n):
    Flag=False
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            Flag=False
            break
        else:
            Flag=True
    return Flag

print(is_prime(int(input("Enter a number: "))))