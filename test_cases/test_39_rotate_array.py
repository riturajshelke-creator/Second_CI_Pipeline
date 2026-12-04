import importlib

module = importlib.import_module("codes.39_rotate_array")


def test_rotate_array():
    assert module.rotate_array([1, 2, 3, 4, 5]) == [2, 3, 4, 5, 1]


def test_single_element():
    assert module.rotate_array([5]) == [5]


def test_empty_array():
    assert module.rotate_array([]) == []


def test_two_elements():
    assert module.rotate_array([10, 20]) == [20, 10]


def test_negative_numbers():
    assert module.rotate_array([-1, -2, -3]) == [-2, -3, -1]