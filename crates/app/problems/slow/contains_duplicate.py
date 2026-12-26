# Contains Duplicate
#
# Return True if any number is in the list more than once. It must be quick for long
# lists too.
#
# [1, 2, 3, 1] -> True
#
# https://leetcode.com/problems/contains-duplicate
# Press Cmd+B to run the tests.


def has_duplicate(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]: return True
    return False


# ---- Tests ----


def test_example():
    assert has_duplicate([1, 2, 3, 1]) == True


def test_all_different():
    assert has_duplicate([1, 2, 3, 4]) == False


def test_several():
    assert has_duplicate([1, 1, 1, 3, 3]) == True


def test_not_the_first():
    assert has_duplicate([1, 2, 2]) == True


def test_apart():
    assert has_duplicate([1, 2, 3, 4, 2]) == True


def test_one_number():
    assert has_duplicate([5]) == False


def test_long_list():
    assert has_duplicate(list(range(150_000))) == False


def test_negative_isnt_the_last():
    assert has_duplicate([-1, 0, 1]) == False
