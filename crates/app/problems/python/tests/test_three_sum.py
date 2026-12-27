# Tests for three_sum.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from three_sum import three_sum


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]


def test_none():
    assert groups(three_sum([0, 1, 1])) == []


def test_zeros():
    assert groups(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_no_repeats():
    assert groups(three_sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]


def test_several():
    assert groups(three_sum([-4, -2, -2, 0, 2, 2, 4])) == [[-4, 0, 4], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]


def test_long_list():
    assert groups(three_sum(list(range(1, 1_500)) + [-3])) == [[-3, 1, 2]]


def test_many_repeats():
    assert groups(three_sum([-2, 0, 0, 0, 2, 2, 2])) == [[-2, 0, 2], [0, 0, 0]]


def test_only_positive():
    assert groups(three_sum([1, 2, 3])) == []


def test_only_negative():
    assert groups(three_sum([-1, -2, -3])) == []


def test_exactly_three():
    assert groups(three_sum([3, -1, -2])) == [[-2, -1, 3]]


def test_two_groups_share_a_number():
    assert groups(three_sum([-3, 1, 2, 0, 3])) == [[-3, 0, 3], [-3, 1, 2]]


def test_random_1():
    assert groups(three_sum([-3, -2, -2, 2, -1, 1, -2, -5, -4])) == [[-3, 1, 2]]


def test_random_2():
    assert groups(three_sum([2, -4, -6, 0, -3, 4, -2, -6, -3])) == [[-6, 2, 4], [-4, 0, 4], [-2, 0, 2]]


def test_random_3():
    assert groups(three_sum([4, 6, -4, 6, -2])) == [[-4, -2, 6]]


def test_random_4():
    assert groups(three_sum([-6, -5, 4, -4, 0, 5, -4, -3, 1])) == [[-6, 1, 5], [-5, 0, 5], [-5, 1, 4], [-4, 0, 4]]


def test_random_5():
    assert groups(three_sum([4, 4, 6, 6, 2, -1, -3, 5, -5])) == [[-5, -1, 6], [-3, -1, 4]]


def test_random_6():
    assert groups(three_sum([-5, 5, -6, -1, -4, -4, -4, 2])) == [[-4, -1, 5]]


def test_random_7():
    assert groups(three_sum([3, 5, 3, -1, -2])) == [[-2, -1, 3]]


def test_random_8():
    assert groups(three_sum([-1, 3, 3, -3, 6, 4, 4])) == [[-3, -1, 4]]


def test_random_9():
    assert groups(three_sum([-3, -5, -4, -3, -3, 3, 6])) == [[-3, -3, 6]]


def test_random_10():
    assert groups(three_sum([4, -4, 1, -4, 2, -4, -3])) == [[-3, 1, 2]]


def test_random_11():
    assert groups(three_sum([1, -2, 2, 6, 2, -4])) == [[-4, -2, 6], [-4, 2, 2]]


def test_random_12():
    assert groups(three_sum([-6, -5, -2, -6, -2, 6, 4, 1, 3])) == [[-5, 1, 4], [-2, -2, 4]]


def test_random_13():
    assert groups(three_sum([-4, 0, 5, 1, 2, 4, -4])) == [[-4, 0, 4]]


def test_random_14():
    assert groups(three_sum([5, 1, 4, -1, -6, 1, -3, 6, 0])) == [[-6, 0, 6], [-6, 1, 5], [-3, -1, 4], [-1, 0, 1]]


def test_random_15():
    assert groups(three_sum([-5, -6, 3, 5, -5])) == []


def test_random_16():
    assert groups(three_sum([6, -2, 3, 5, 3, 0, -5])) == [[-5, 0, 5]]


def test_random_17():
    assert groups(three_sum([-5, -4, 2, -1])) == []


def test_random_18():
    assert groups(three_sum([-6, 2, 3, -2, 4, -5])) == [[-6, 2, 4], [-5, 2, 3]]


def test_random_19():
    assert groups(three_sum([0, -4, 2, -6])) == []


def test_random_20():
    assert groups(three_sum([-3, -5, 3, -5])) == []


def test_random_21():
    assert groups(three_sum([-5, 1, -5, 4, 3, -1])) == [[-5, 1, 4]]


def test_random_22():
    assert groups(three_sum([3, -4, -4, 1, -5, -2, 5, 5])) == [[-4, 1, 3]]


def test_random_23():
    assert groups(three_sum([6, 3, 2, -3, 3, 3, 0, 3])) == [[-3, 0, 3]]


def test_random_24():
    assert groups(three_sum([-3, -6, -5, 3, -5, -4, 6, -3])) == [[-3, -3, 6]]


def test_random_25():
    assert groups(three_sum([6, 2, 5, -5])) == []


def test_every_call_starts_fresh():
    assert groups(three_sum([0, 1, 1])) == []
    assert groups(three_sum([5, 1, 4, -1, -6, 1, -3, 6, 0])) == [[-6, 0, 6], [-6, 1, 5], [-3, -1, 4], [-1, 0, 1]]
    assert groups(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]
    assert groups(three_sum([-6, -5, 4, -4, 0, 5, -4, -3, 1])) == [[-6, 1, 5], [-5, 0, 5], [-5, 1, 4], [-4, 0, 4]]
    assert groups(three_sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]
    assert groups(three_sum([0, 1, 1])) == []
    assert groups(three_sum([5, 1, 4, -1, -6, 1, -3, 6, 0])) == [[-6, 0, 6], [-6, 1, 5], [-3, -1, 4], [-1, 0, 1]]
