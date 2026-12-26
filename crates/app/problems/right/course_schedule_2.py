# Course Schedule
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return True if it's possible to finish them all.
#
# 2 courses with [[1, 0]] -> True, but with [[1, 0], [0, 1]] -> False
#
# https://leetcode.com/problems/course-schedule
# Press Cmd+B to run the tests.


def can_finish(count, needs):
    after = [[] for _ in range(count)]
    left = [0] * count
    for a, b in needs:
        after[b].append(a)
        left[a] += 1
    ready = [c for c in range(count) if left[c] == 0]
    done = 0
    while ready:
        c = ready.pop()
        done += 1
        for a in after[c]:
            left[a] -= 1
            if left[a] == 0:
                ready.append(a)
    return done == count


# ---- Tests ----


def test_example():
    assert can_finish(2, [[1, 0]]) == True


def test_each_needs_the_other():
    assert can_finish(2, [[1, 0], [0, 1]]) == False


def test_no_rules():
    assert can_finish(3, []) == True


def test_bigger_circle():
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) == False


def test_shared_need():
    assert can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True


def test_separate_groups():
    assert can_finish(5, [[1, 0], [3, 4], [4, 3]]) == False


def test_needs_a_higher_number():
    assert can_finish(3, [[0, 1], [1, 2]]) == True


def test_several_needs_each():
    assert can_finish(4, [[1, 2], [2, 1], [1, 0], [3, 1]]) == False
