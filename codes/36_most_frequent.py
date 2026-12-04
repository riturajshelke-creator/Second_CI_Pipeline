from collections import Counter

def most_frequent(numbers):
    if not numbers:
        return None

    counts = Counter(numbers)
    return counts.most_common(1)[0][0]

