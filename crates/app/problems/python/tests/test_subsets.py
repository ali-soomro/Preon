# Tests for subsets.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from subsets import subsets


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


def test_one_number():
    assert groups(subsets([0])) == [[], [0]]


def test_two_numbers():
    assert groups(subsets([5, 4])) == [[], [4], [4, 5], [5]]


def test_ten_numbers():
    found = groups(subsets(list(range(10))))
    assert len(found) == 1024
    assert len({tuple(group) for group in found}) == 1024, "some groups are there twice"


def test_negative_numbers():
    assert groups(subsets([-1, 1])) == [[], [-1], [-1, 1], [1]]


def test_not_in_order():
    assert groups(subsets([3, 1, 2])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


def test_with_a_zero():
    assert groups(subsets([0, 5])) == [[], [0], [0, 5], [5]]


def test_four_numbers():
    assert groups(subsets([1, 2, 3, 4])) == [[], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [1, 2, 4], [1, 3], [1, 3, 4], [1, 4], [2], [2, 3], [2, 3, 4], [2, 4], [3], [3, 4], [4]]


def test_random_1():
    assert groups(subsets([-5, -8, 11])) == [[], [-8], [-8, -5], [-8, -5, 11], [-8, 11], [-5], [-5, 11], [11]]


def test_random_2():
    assert groups(subsets([-1, 18])) == [[], [-1], [-1, 18], [18]]


def test_random_3():
    assert groups(subsets([20, 17, 6, 18])) == [[], [6], [6, 17], [6, 17, 18], [6, 17, 18, 20], [6, 17, 20], [6, 18], [6, 18, 20], [6, 20], [17], [17, 18], [17, 18, 20], [17, 20], [18], [18, 20], [20]]


def test_random_4():
    assert groups(subsets([-9, 7, 19])) == [[], [-9], [-9, 7], [-9, 7, 19], [-9, 19], [7], [7, 19], [19]]


def test_random_5():
    assert groups(subsets([7, 3, 15, -7])) == [[], [-7], [-7, 3], [-7, 3, 7], [-7, 3, 7, 15], [-7, 3, 15], [-7, 7], [-7, 7, 15], [-7, 15], [3], [3, 7], [3, 7, 15], [3, 15], [7], [7, 15], [15]]


def test_random_6():
    assert groups(subsets([5])) == [[], [5]]


def test_random_7():
    assert groups(subsets([17, -1, -7])) == [[], [-7], [-7, -1], [-7, -1, 17], [-7, 17], [-1], [-1, 17], [17]]


def test_random_8():
    assert groups(subsets([17])) == [[], [17]]


def test_random_9():
    assert groups(subsets([20, 19])) == [[], [19], [19, 20], [20]]


def test_random_10():
    assert groups(subsets([-6, 0])) == [[], [-6], [-6, 0], [0]]


def test_random_11():
    assert groups(subsets([5, -4])) == [[], [-4], [-4, 5], [5]]


def test_random_12():
    assert groups(subsets([-4])) == [[], [-4]]


def test_random_13():
    assert groups(subsets([-6, 10])) == [[], [-6], [-6, 10], [10]]


def test_random_14():
    assert groups(subsets([7])) == [[], [7]]


def test_random_15():
    assert groups(subsets([14, -4])) == [[], [-4], [-4, 14], [14]]


def test_random_16():
    assert groups(subsets([-8, -9, 20])) == [[], [-9], [-9, -8], [-9, -8, 20], [-9, 20], [-8], [-8, 20], [20]]


def test_random_17():
    assert groups(subsets([-7, 14, 13, 10])) == [[], [-7], [-7, 10], [-7, 10, 13], [-7, 10, 13, 14], [-7, 10, 14], [-7, 13], [-7, 13, 14], [-7, 14], [10], [10, 13], [10, 13, 14], [10, 14], [13], [13, 14], [14]]


def test_random_18():
    assert groups(subsets([10, 13])) == [[], [10], [10, 13], [13]]


def test_random_19():
    assert groups(subsets([-4, 1, 17, 2])) == [[], [-4], [-4, 1], [-4, 1, 2], [-4, 1, 2, 17], [-4, 1, 17], [-4, 2], [-4, 2, 17], [-4, 17], [1], [1, 2], [1, 2, 17], [1, 17], [2], [2, 17], [17]]


def test_random_20():
    assert groups(subsets([-8, -1, -6])) == [[], [-8], [-8, -6], [-8, -6, -1], [-8, -1], [-6], [-6, -1], [-1]]


def test_random_21():
    assert groups(subsets([18])) == [[], [18]]


def test_random_22():
    assert groups(subsets([12])) == [[], [12]]


def test_random_23():
    assert groups(subsets([0, -5, -7, 19])) == [[], [-7], [-7, -5], [-7, -5, 0], [-7, -5, 0, 19], [-7, -5, 19], [-7, 0], [-7, 0, 19], [-7, 19], [-5], [-5, 0], [-5, 0, 19], [-5, 19], [0], [0, 19], [19]]


def test_random_24():
    assert groups(subsets([13, 20])) == [[], [13], [13, 20], [20]]


def test_random_25():
    assert groups(subsets([7, 20, 17, 0])) == [[], [0], [0, 7], [0, 7, 17], [0, 7, 17, 20], [0, 7, 20], [0, 17], [0, 17, 20], [0, 20], [7], [7, 17], [7, 17, 20], [7, 20], [17], [17, 20], [20]]


def test_every_call_starts_fresh():
    assert groups(subsets([0])) == [[], [0]]
    assert groups(subsets([7, 20, 17, 0])) == [[], [0], [0, 7], [0, 7, 17], [0, 7, 17, 20], [0, 7, 20], [0, 17], [0, 17, 20], [0, 20], [7], [7, 17], [7, 17, 20], [7, 20], [17], [17, 20], [20]]
    assert groups(subsets([5])) == [[], [5]]
    assert groups(subsets([0, -5, -7, 19])) == [[], [-7], [-7, -5], [-7, -5, 0], [-7, -5, 0, 19], [-7, -5, 19], [-7, 0], [-7, 0, 19], [-7, 19], [-5], [-5, 0], [-5, 0, 19], [-5, 19], [0], [0, 19], [19]]
    assert groups(subsets([17])) == [[], [17]]
    assert groups(subsets([0])) == [[], [0]]
    assert groups(subsets([7, 20, 17, 0])) == [[], [0], [0, 7], [0, 7, 17], [0, 7, 17, 20], [0, 7, 20], [0, 17], [0, 17, 20], [0, 20], [7], [7, 17], [7, 17, 20], [7, 20], [17], [17, 20], [20]]
