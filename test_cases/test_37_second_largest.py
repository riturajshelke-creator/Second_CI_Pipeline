import importlib

module = importlib.import_module("codes.37_second_largest")


def test_second_largest():
    assert module.second_largest([10, 20, 30, 40]) == 30


def test_duplicate_numbers():
    assert module.second_largest([10, 20, 20, 30]) == 20


def test_negative_numbers():
    assert module.second_largest([-10, -20, -5]) == -10


def test_single_element():
    assert module.second_largest([5]) is None


def test_empty_list():
    assert module.second_largest([]) is None