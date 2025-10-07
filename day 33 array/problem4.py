#This is problem 4
"""
Problem 4: Reverse an Array
Write a function that reverses an array without using reverse() or slicing.
👉 Example: [1, 2, 3, 4] → [4, 3, 2, 1]
"""
def reverses(array:list):
    otp=[]
    if not array:
        return None
    for i in range(len(array)-1,-1,-1):
        otp.append(array[i])
    return otp
print(reverses([1, 2, 3, 4]))
