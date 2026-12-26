# Search a 2D Matrix
#
# Every row of the grid is in order, and each row starts with a bigger number than the
# one before ends with. Return True if the target is in the grid. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# https://leetcode.com/problems/search-a-2d-matrix
# Press Cmd+B to run the tests.


def contains(grid, target):
    width = len(grid[0]); low, high = 0, len(grid) * width - 1
    while low <= high:
        middle = (low + high) // 2; n = grid[middle // width][middle % width]
        if n == target: return True
        if n < target: low = middle + 1
        else: high = middle - 1
    return False


# ---- Tests ----


class Counted(list):
    # A list that counts how often you look at its numbers.
    looks = 0

    def __getitem__(self, i):
        self.looks += len(range(*i.indices(len(self)))) if isinstance(i, slice) else 1
        return list.__getitem__(self, i)

    def __iter__(self):
        return (self[i] for i in range(len(self)))

    def __contains__(self, number):
        return any(number == other for other in self)

    def index(self, number, *between):
        self.looks += len(self)
        return list.index(self, number, *between)

    def __add__(self, other):
        return list(iter(self)) + list(iter(other))

    def __radd__(self, other):
        return list(iter(other)) + list(iter(self))

    def __reversed__(self):
        return iter(list(iter(self))[::-1])

    def copy(self):
        return list(iter(self))

    def count(self, number):
        return list(iter(self)).count(number)


def test_example():
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) == True


def test_not_there():
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) == False


def test_between_two_rows():
    assert contains([[1, 3], [10, 11]], 8) == False


def test_the_first():
    assert contains([[1, 3], [10, 11]], 1) == True


def test_the_last():
    assert contains([[1, 3], [10, 11]], 11) == True


def test_too_big():
    assert contains([[1, 3], [10, 11]], 12) == False


def test_one_number():
    assert contains([[1]], 1) == True


def test_few_looks():
    grid = [Counted(range(row * 500, row * 500 + 500)) for row in range(500)]
    assert contains(grid, 249_998) == True
    looks = sum(row.looks for row in grid)
    assert looks <= 20_000, f"you looked at {looks} numbers"


def test_last_of_a_wide_grid():
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60) == True
