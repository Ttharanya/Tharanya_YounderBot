'''Write a Python function that takes a string where letters are followed by numbers (1-99) and expands it accordingly.
Input: "a1b10" Output: "abbbbbbbbbb"
Input: "b3c6d15" Output: "bbbccccccddddddddddddddd"'''
def expand_string(s):
    characters=[]
    result=""
    i=0
    while i<len(s):
        if s[i].isalpha():
            characters.append(s[i])
        elif s[i].isdigit():
            start=i
            while i<len(s) and s[i].isdigit():
                i+=1
            count=int(s[start:i])
            result+=characters[-1]*count
            i-=1
        i+=1
    return result
print(expand_string(input("Enter a string: ")))