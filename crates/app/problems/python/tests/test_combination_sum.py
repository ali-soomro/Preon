# Tests for combination_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from combination_sum import combinations


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(combinations([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]


def test_several():
    assert groups(combinations([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]


def test_impossible():
    assert groups(combinations([2], 1)) == []


def test_same_one_again():
    assert groups(combinations([1], 3)) == [[1, 1, 1]]


def test_not_in_order():
    assert groups(combinations([5, 2, 3], 5)) == [[2, 3], [5]]


def test_small_one_comes_last():
    assert groups(combinations([3, 5, 2], 5)) == [[2, 3], [5]]


def test_exactly_one_number():
    assert groups(combinations([4, 9], 4)) == [[4]]


def test_all_too_big():
    assert groups(combinations([5, 6], 4)) == []


def test_two_kinds():
    assert groups(combinations([3, 4], 12)) == [[3, 3, 3, 3], [4, 4, 4]]


def test_random_1():
    assert groups(combinations([4, 5], 5)) == [[5]]


def test_random_2():
    assert groups(combinations([7, 4, 6, 3], 8)) == [[4, 4]]


def test_random_3():
    assert groups(combinations([4, 2, 6], 5)) == []


def test_random_4():
    assert groups(combinations([3, 7], 5)) == []


def test_random_5():
    assert groups(combinations([7, 9, 4, 8], 5)) == []


def test_random_6():
    assert groups(combinations([7, 5], 12)) == [[5, 7]]


def test_random_7():
    assert groups(combinations([3, 2, 7, 4], 9)) == [[2, 2, 2, 3], [2, 3, 4], [2, 7], [3, 3, 3]]


def test_random_8():
    assert groups(combinations([8, 3], 7)) == []


def test_random_9():
    assert groups(combinations([3, 6, 5, 4], 6)) == [[3, 3], [6]]


def test_random_10():
    assert groups(combinations([3, 5], 8)) == [[3, 5]]


def test_random_11():
    assert groups(combinations([8, 6, 7, 4], 7)) == [[7]]


def test_random_12():
    assert groups(combinations([8, 4], 4)) == [[4]]


def test_random_13():
    assert groups(combinations([3, 7], 14)) == [[7, 7]]


def test_random_14():
    assert groups(combinations([4, 3, 2], 14)) == [[2, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 4], [2, 2, 2, 2, 3, 3], [2, 2, 2, 4, 4], [2, 2, 3, 3, 4], [2, 3, 3, 3, 3], [2, 4, 4, 4], [3, 3, 4, 4]]


def test_random_15():
    assert groups(combinations([6, 5, 2], 13)) == [[2, 2, 2, 2, 5], [2, 5, 6]]


def test_random_16():
    assert groups(combinations([7, 3, 8], 9)) == [[3, 3, 3]]


def test_random_17():
    assert groups(combinations([7, 3, 5], 8)) == [[3, 5]]


def test_random_18():
    assert groups(combinations([4, 2, 8, 5], 13)) == [[2, 2, 2, 2, 5], [2, 2, 4, 5], [4, 4, 5], [5, 8]]


def test_random_19():
    assert groups(combinations([4, 6], 10)) == [[4, 6]]


def test_random_20():
    assert groups(combinations([2, 7, 9, 5], 8)) == [[2, 2, 2, 2]]


def test_every_call_starts_fresh():
    tests = [test_example, test_several, test_impossible, test_same_one_again, test_not_in_order,
             test_small_one_comes_last, test_exactly_one_number, test_all_too_big, test_two_kinds,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
