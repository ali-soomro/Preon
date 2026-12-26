# K Closest Points to Origin
#
# Each point is [x, y]. Return the k points that are nearest to [0, 0], in any order.
# Distance is measured in a straight line. There's never a tie for the last place.
#
# [[1, 3], [-2, 2]] and 1 -> [[-2, 2]]
#
# https://leetcode.com/problems/k-closest-points-to-origin
# Press Cmd+B to run the tests.


def closest(points, k):
    by = {x * x + y * y: [x, y] for x, y in points}
    return [by[d] for d in sorted(by)[:k]]


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(sorted(closest([[1, 3], [-2, 2]], 1))) == [[-2, 2]]


def test_two_points():
    assert plain(sorted(closest([[3, 3], [5, -1], [-2, 4]], 2))) == [[-2, 4], [3, 3]]


def test_all_of_them():
    assert plain(sorted(closest([[1, 1], [0, 0]], 2))) == [[0, 0], [1, 1]]


def test_straight_line_distance():
    assert plain(sorted(closest([[3, 3], [0, 5]], 1))) == [[3, 3]]


def test_both_numbers_count():
    assert plain(sorted(closest([[4, 4], [0, 5]], 1))) == [[0, 5]]


def test_equally_far():
    assert plain(sorted(closest([[0, 1], [5, 5], [1, 0]], 2))) == [[0, 1], [1, 0]]
