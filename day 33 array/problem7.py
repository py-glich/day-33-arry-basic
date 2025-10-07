#This is problem 7
"""
Problem 7: Remove Duplicates
Write a function that removes duplicates from an array.
👉 Example: [1, 2, 2, 3, 4, 4, 5] → [1, 2, 3, 4, 5]
"""
def removes_duplicates(arry:list):
    result=[]
    for num in arry:
        if num not in result:
            result.append(num)
    return result
print(removes_duplicates([1, 2, 2, 3, 4, 4, 5]))