#This is problem 10
"""
Problem 10: Rotate Array
Rotate the elements of an array to the right by k steps.
👉 Example: [1, 2, 3, 4, 5], k=2 → [4, 5, 1, 2, 3]
"""
def rotate_array(arry:list,k:int)->list:
    if not arry:
        return []
    k=k%len(arry)
    return arry[-k:]+arry[:-k]
print(rotate_array([1, 2, 3, 4, 5], 2))