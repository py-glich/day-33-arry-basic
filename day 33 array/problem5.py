#This is problem 5
"""
Problem 5: Count Even and Odd Numbers
Count how many even and odd numbers are in an array.
👉 Example: [1, 2, 3, 4, 5] → Even=2, Odd=3
"""
def count(num:list):
    even=0
    odd=0
    for i in num:
        if i%2==0:
            even+=1
        else:
            odd+=1
    return even
print(count([1, 2, 3, 4, 5]))