def rotate_array(numbers):
    if not numbers:
        return numbers

    return numbers[1:] + numbers[:1]