#This is problem 8
"""
Problem 8: Linear Search
Write a function linear_search(arr, target) that searches for a number in an array and returns its index (or -1 if not found).
"""
def linear_search(arr, target):
    for num in (len(arr)):
        if arr[num]==target:
            return num
    return -1
print(linear_search([10, 20, 30, 40, 50], 60))
