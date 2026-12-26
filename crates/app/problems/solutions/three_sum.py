# 3Sum
#
# Find every group of three numbers from the list that add up to 0. Each position can
# be used once per group. Return each different group once. The order of the groups,
# and of the numbers in them, doesn't matter. It must be quick for long lists too.
#
# [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
#
# https://leetcode.com/problems/3sum
# Press Cmd+B to run the tests.


def three_sum(numbers):
    numbers, found = sorted(numbers), []
    for i, a in enumerate(numbers):
        if i and a == numbers[i - 1]: continue
        low, high = i + 1, len(numbers) - 1
        while low < high:
            total = a + numbers[low] + numbers[high]
            if total < 0: low += 1
            elif total > 0: high -= 1
            else:
                found.append([a, numbers[low], numbers[high]]); low += 1
                while low < high and numbers[low] == numbers[low - 1]: low += 1
    return found


# ---- Tests ----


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
