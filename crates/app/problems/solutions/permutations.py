# Permutations
#
# Return every possible order of the numbers, which are all different. The orders can
# come in any sequence.
#
# [1, 2, 3] -> [1, 2, 3], [1, 3, 2], [2, 1, 3] and three more
#
# https://leetcode.com/problems/permutations
# Press Cmd+B to run the tests.


def permutations(numbers):
    if not numbers: return [[]]
    return [[n] + rest for i, n in enumerate(numbers) for rest in permutations(numbers[:i] + numbers[i + 1:])]


# ---- Tests ----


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
