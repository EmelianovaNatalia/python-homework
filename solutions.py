def maxTriSum(numbers):
    unique_numbers = set(numbers)
    sorted_numbers = sorted(unique_numbers)
    top_three = sorted_numbers[-3:]
    return sum(top_three)