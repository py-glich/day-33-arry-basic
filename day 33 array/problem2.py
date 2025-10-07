#This is problem 2
"""
Problem 2: Maximum Element
Find the largest element in an array.
👉 Example: [3, 7, 2, 9, 5] → 9
"""
def largest_element(array: list):
    if not array:
        return None
    box=array[0]
    for i in array:
        if box<i:
            box=i
    return box
print(largest_element([3, 7, 2, 9, 5]))
print(largest_element([]))