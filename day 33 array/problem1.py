#This is problem 1
"""
Problem 1: Array Sum
Write a function array_sum(arr) that returns the sum of all elements in the array.
👉 Example: [1, 2, 3, 4] → 10
"""
def array_sum(arr:list):
    total=0
    for i in arr:
        total+=i
    return total
print(array_sum([1,2,3,4]))
print(array_sum([1,8,9,7]))


