# Tests for permutations.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from permutations import permutations


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(sorted(permutations([1, 2, 3]))) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]


def test_two_numbers():
    assert plain(sorted(permutations([0, 1]))) == [[0, 1], [1, 0]]


def test_one_number():
    assert plain(sorted(permutations([1]))) == [[1]]


def test_six_numbers():
    found = list(permutations([1, 2, 3, 4, 5, 6]))
    assert len(found) == 720
    assert len({tuple(order) for order in found}) == 720, "some orders are there twice"


def test_negative_numbers():
    assert plain(sorted(permutations([-1, 1]))) == [[-1, 1], [1, -1]]


def test_five_numbers():
    found = list(permutations([5, 3, 8, 1, 9]))
    assert len(found) == 120
    assert len({tuple(order) for order in found}) == 120, "some orders are there twice"


def test_random_1():
    assert plain(sorted(permutations([-7, -9, 4]))) == [[-9, -7, 4], [-9, 4, -7], [-7, -9, 4], [-7, 4, -9], [4, -9, -7], [4, -7, -9]]


def test_random_2():
    assert plain(sorted(permutations([-5, -3]))) == [[-5, -3], [-3, -5]]


def test_random_3():
    assert plain(sorted(permutations([-9, 3, -6]))) == [[-9, -6, 3], [-9, 3, -6], [-6, -9, 3], [-6, 3, -9], [3, -9, -6], [3, -6, -9]]


def test_random_4():
    assert plain(sorted(permutations([-9, 0, -3]))) == [[-9, -3, 0], [-9, 0, -3], [-3, -9, 0], [-3, 0, -9], [0, -9, -3], [0, -3, -9]]


def test_random_5():
    assert plain(sorted(permutations([-6, -3, 9]))) == [[-6, -3, 9], [-6, 9, -3], [-3, -6, 9], [-3, 9, -6], [9, -6, -3], [9, -3, -6]]


def test_random_6():
    assert plain(sorted(permutations([-9, 7]))) == [[-9, 7], [7, -9]]


def test_random_7():
    assert plain(sorted(permutations([7, -1, 6]))) == [[-1, 6, 7], [-1, 7, 6], [6, -1, 7], [6, 7, -1], [7, -1, 6], [7, 6, -1]]


def test_random_8():
    assert plain(sorted(permutations([6, -2, 1]))) == [[-2, 1, 6], [-2, 6, 1], [1, -2, 6], [1, 6, -2], [6, -2, 1], [6, 1, -2]]


def test_random_9():
    assert plain(sorted(permutations([8, -1]))) == [[-1, 8], [8, -1]]


def test_random_10():
    assert plain(sorted(permutations([-1, 8]))) == [[-1, 8], [8, -1]]


def test_random_11():
    assert plain(sorted(permutations([2, -9]))) == [[-9, 2], [2, -9]]


def test_random_12():
    assert plain(sorted(permutations([7, -4, 4]))) == [[-4, 4, 7], [-4, 7, 4], [4, -4, 7], [4, 7, -4], [7, -4, 4], [7, 4, -4]]


def test_random_13():
    assert plain(sorted(permutations([-9, 1, 4]))) == [[-9, 1, 4], [-9, 4, 1], [1, -9, 4], [1, 4, -9], [4, -9, 1], [4, 1, -9]]


def test_random_14():
    assert plain(sorted(permutations([-5, -9]))) == [[-9, -5], [-5, -9]]


def test_random_15():
    assert plain(sorted(permutations([3, -6]))) == [[-6, 3], [3, -6]]


def test_random_16():
    assert plain(sorted(permutations([-2, -5, 4]))) == [[-5, -2, 4], [-5, 4, -2], [-2, -5, 4], [-2, 4, -5], [4, -5, -2], [4, -2, -5]]


def test_random_17():
    assert plain(sorted(permutations([-3, 7]))) == [[-3, 7], [7, -3]]


def test_random_18():
    assert plain(sorted(permutations([-8, -7]))) == [[-8, -7], [-7, -8]]


def test_random_19():
    assert plain(sorted(permutations([7, 5, -6]))) == [[-6, 5, 7], [-6, 7, 5], [5, -6, 7], [5, 7, -6], [7, -6, 5], [7, 5, -6]]


def test_random_20():
    assert plain(sorted(permutations([7, -3, -7]))) == [[-7, -3, 7], [-7, 7, -3], [-3, -7, 7], [-3, 7, -7], [7, -7, -3], [7, -3, -7]]


def test_every_call_starts_fresh():
    assert plain(sorted(permutations([1]))) == [[1]]
    assert plain(sorted(permutations([7, -3, -7]))) == [[-7, -3, 7], [-7, 7, -3], [-3, -7, 7], [-3, 7, -7], [7, -7, -3], [7, -3, -7]]
    assert plain(sorted(permutations([0, 1]))) == [[0, 1], [1, 0]]
    assert plain(sorted(permutations([7, 5, -6]))) == [[-6, 5, 7], [-6, 7, 5], [5, -6, 7], [5, 7, -6], [7, -6, 5], [7, 5, -6]]
    assert plain(sorted(permutations([-1, 1]))) == [[-1, 1], [1, -1]]
    assert plain(sorted(permutations([1]))) == [[1]]
    assert plain(sorted(permutations([7, -3, -7]))) == [[-7, -3, 7], [-7, 7, -3], [-3, -7, 7], [-3, 7, -7], [7, -7, -3], [7, -3, -7]]
