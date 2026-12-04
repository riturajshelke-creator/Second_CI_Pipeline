def second_largest(numbers):
    unique_numbers = sorted(set(numbers))

    if len(unique_numbers) < 2:
        return None

    return unique_numbers[-2]