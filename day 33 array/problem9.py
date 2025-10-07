#This is problem 9
"""
Problem 9: Check if Array is Sorted
Write a function that checks if an array is sorted in ascending order.
👉 Example: [1, 2, 3, 4] → True, [3, 1, 2] → False
"""
def is_sorted(arry:list)->bool:
    for i in range(len(arry) - 1):
        if arry[i] > arry[i + 1]:
            return False
    return True
# Test cases
print(is_sorted([1, 2, 3, 4]))   # ✅ True
print(is_sorted([3, 1, 2]))      # ❌ False
print(is_sorted([5]))            # ✅ True
print(is_sorted([]))             # ✅ True
print(is_sorted([1, 2, 2, 3]))   # ✅ True