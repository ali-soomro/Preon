# Tests for combinations.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from combinations import combinations


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(combinations(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]


def test_only_one():
    assert groups(combinations(1, 1)) == [[1]]


def test_all_of_them():
    assert groups(combinations(3, 3)) == [[1, 2, 3]]


def test_one_at_a_time():
    assert groups(combinations(3, 1)) == [[1], [2], [3]]


def test_ten_and_five():
    found = groups(combinations(10, 5))
    assert len(found) == 252
    assert len({tuple(group) for group in found}) == 252, "some choices are there twice"


def test_two_and_one():
    assert groups(combinations(2, 1)) == [[1], [2]]


def test_all_but_one():
    assert groups(combinations(4, 3)) == [[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4]]


def test_twelve_and_two():
    found = groups(combinations(12, 2))
    assert len(found) == 66
    assert len({tuple(group) for group in found}) == 66, "some choices are there twice"
    assert all(1 <= a < b <= 12 for a, b in found)


def test_random_1():
    assert groups(combinations(9, 8)) == [[1, 2, 3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6, 7, 9], [1, 2, 3, 4, 5, 6, 8, 9], [1, 2, 3, 4, 5, 7, 8, 9], [1, 2, 3, 4, 6, 7, 8, 9], [1, 2, 3, 5, 6, 7, 8, 9], [1, 2, 4, 5, 6, 7, 8, 9], [1, 3, 4, 5, 6, 7, 8, 9], [2, 3, 4, 5, 6, 7, 8, 9]]


def test_random_2():
    assert groups(combinations(6, 1)) == [[1], [2], [3], [4], [5], [6]]


def test_random_3():
    assert groups(combinations(2, 2)) == [[1, 2]]


def test_random_4():
    assert groups(combinations(7, 5)) == [[1, 2, 3, 4, 5], [1, 2, 3, 4, 6], [1, 2, 3, 4, 7], [1, 2, 3, 5, 6], [1, 2, 3, 5, 7], [1, 2, 3, 6, 7], [1, 2, 4, 5, 6], [1, 2, 4, 5, 7], [1, 2, 4, 6, 7], [1, 2, 5, 6, 7], [1, 3, 4, 5, 6], [1, 3, 4, 5, 7], [1, 3, 4, 6, 7], [1, 3, 5, 6, 7], [1, 4, 5, 6, 7], [2, 3, 4, 5, 6], [2, 3, 4, 5, 7], [2, 3, 4, 6, 7], [2, 3, 5, 6, 7], [2, 4, 5, 6, 7], [3, 4, 5, 6, 7]]


def test_random_5():
    assert groups(combinations(8, 2)) == [[1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [2, 3], [2, 4], [2, 5], [2, 6], [2, 7], [2, 8], [3, 4], [3, 5], [3, 6], [3, 7], [3, 8], [4, 5], [4, 6], [4, 7], [4, 8], [5, 6], [5, 7], [5, 8], [6, 7], [6, 8], [7, 8]]


def test_random_6():
    assert groups(combinations(5, 3)) == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 3, 4], [1, 3, 5], [1, 4, 5], [2, 3, 4], [2, 3, 5], [2, 4, 5], [3, 4, 5]]


def test_random_7():
    assert groups(combinations(7, 6)) == [[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7], [1, 2, 3, 4, 6, 7], [1, 2, 3, 5, 6, 7], [1, 2, 4, 5, 6, 7], [1, 3, 4, 5, 6, 7], [2, 3, 4, 5, 6, 7]]


def test_random_8():
    assert groups(combinations(3, 2)) == [[1, 2], [1, 3], [2, 3]]


def test_random_9():
    assert groups(combinations(6, 4)) == [[1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 3, 6], [1, 2, 4, 5], [1, 2, 4, 6], [1, 2, 5, 6], [1, 3, 4, 5], [1, 3, 4, 6], [1, 3, 5, 6], [1, 4, 5, 6], [2, 3, 4, 5], [2, 3, 4, 6], [2, 3, 5, 6], [2, 4, 5, 6], [3, 4, 5, 6]]


def test_random_10():
    assert groups(combinations(4, 4)) == [[1, 2, 3, 4]]


def test_random_11():
    assert groups(combinations(8, 1)) == [[1], [2], [3], [4], [5], [6], [7], [8]]


def test_random_12():
    assert groups(combinations(8, 8)) == [[1, 2, 3, 4, 5, 6, 7, 8]]


def test_random_13():
    assert groups(combinations(6, 5)) == [[1, 2, 3, 4, 5], [1, 2, 3, 4, 6], [1, 2, 3, 5, 6], [1, 2, 4, 5, 6], [1, 3, 4, 5, 6], [2, 3, 4, 5, 6]]


def test_random_14():
    assert groups(combinations(7, 7)) == [[1, 2, 3, 4, 5, 6, 7]]


def test_random_15():
    assert groups(combinations(9, 9)) == [[1, 2, 3, 4, 5, 6, 7, 8, 9]]


def test_random_16():
    assert groups(combinations(4, 1)) == [[1], [2], [3], [4]]


def test_random_17():
    assert groups(combinations(6, 3)) == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 2, 6], [1, 3, 4], [1, 3, 5], [1, 3, 6], [1, 4, 5], [1, 4, 6], [1, 5, 6], [2, 3, 4], [2, 3, 5], [2, 3, 6], [2, 4, 5], [2, 4, 6], [2, 5, 6], [3, 4, 5], [3, 4, 6], [3, 5, 6], [4, 5, 6]]


def test_random_18():
    assert groups(combinations(5, 4)) == [[1, 2, 3, 4], [1, 2, 3, 5], [1, 2, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5]]


def test_random_19():
    assert groups(combinations(6, 6)) == [[1, 2, 3, 4, 5, 6]]


def test_random_20():
    assert groups(combinations(7, 1)) == [[1], [2], [3], [4], [5], [6], [7]]


def test_every_call_starts_fresh():
    assert groups(combinations(1, 1)) == [[1]]
    assert groups(combinations(5, 3)) == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 3, 4], [1, 3, 5], [1, 4, 5], [2, 3, 4], [2, 3, 5], [2, 4, 5], [3, 4, 5]]
    assert groups(combinations(3, 3)) == [[1, 2, 3]]
    assert groups(combinations(8, 1)) == [[1], [2], [3], [4], [5], [6], [7], [8]]
    assert groups(combinations(2, 2)) == [[1, 2]]
    assert groups(combinations(1, 1)) == [[1]]
    assert groups(combinations(5, 3)) == [[1, 2, 3], [1, 2, 4], [1, 2, 5], [1, 3, 4], [1, 3, 5], [1, 4, 5], [2, 3, 4], [2, 3, 5], [2, 4, 5], [3, 4, 5]]
