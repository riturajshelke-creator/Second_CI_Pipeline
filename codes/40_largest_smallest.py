def find_largest_smallest(numbers):
    if not numbers:
        return None

    largest = max(numbers)
    smallest = min(numbers)

    return largest, smallest