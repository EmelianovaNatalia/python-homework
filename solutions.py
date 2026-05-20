def maxTriSum(numbers):
    unique_numbers = set(numbers)
    sorted_numbers = sorted(unique_numbers)
    top_three = sorted_numbers[-3:]
    return sum(top_three)

def count_single_letters(text):
    letters = [char.lower() for char in text if char.isalpha()]

    counts = {}
    for letter in letters:
        counts[letter] = counts.get(letter, 0) + 1

    unique_letters = set(letters)
    result = 0

    for letter in unique_letters:
        if counts[letter] != 1:
            continue

        code = ord(letter)
        has_neighbor = False

        if code > ord('a') and chr(code - 1) in unique_letters:
            has_neighbor = True

        if code < ord('z') and chr(code + 1) in unique_letters:
            has_neighbor = True

        if not has_neighbor:
            result += 1

    return result

def jumping_number(number):
    digits = str(number)

    for i in range(len(digits) - 1):
        current_digit = int(digits[i])
        next_digit = int(digits[i + 1])

        if abs(current_digit - next_digit) != 1:
            return "Not!!"

    return "Jumping!!"