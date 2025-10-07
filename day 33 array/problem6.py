#This is problem 6
"""
Problem 6: Second Largest Element
Find the second largest element in an array.
👉 Example: [10, 20, 4, 45, 99] → 45
"""
def second_largest(array: list):
    largest = second = int('-inf')
    for num in array:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num
    return second

print(second_largest([10, 20, 4, 45, 99]))
