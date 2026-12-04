import importlib

module = importlib.import_module("codes.38_missing_number")


def test_missing_number():
    assert module.find_missing_number([1, 2, 4, 5], 5) == 3


def test_missing_first_number():
    assert module.find_missing_number([2, 3, 4, 5], 5) == 1


def test_missing_last_number():
    assert module.find_missing_number([1, 2, 3, 4], 5) == 5


def test_single_number():
    assert module.find_missing_number([], 1) == 1