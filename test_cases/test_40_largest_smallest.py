import importlib

module = importlib.import_module("codes.40_largest_smallest")


def test_largest_smallest():
    assert module.find_largest_smallest([10, 20, 5, 40, 2]) == (40, 2)


def test_single_element():
    assert module.find_largest_smallest([5]) == (5, 5)


def test_negative_numbers():
    assert module.find_largest_smallest([-10, -20, -5]) == (-5, -20)


def test_empty_list():
    assert module.find_largest_smallest([]) is None