#This is problem 3
"""
Problem 3: Minimum Element
Find the smallest element in an array.
👉 Example: [8, 4, 6, 1, 9] → 1
"""
def smallest_element(array:list):
    if not array:
        return None
    box=array[0]
    for i in array:
        if box>i:
            box=i
    return box
print(smallest_element([8, 4, 6, 1, 9]))