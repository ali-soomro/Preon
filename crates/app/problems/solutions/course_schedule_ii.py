# Course Schedule II
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return an order in which you can take them all. Any order
# that works is fine. Return an empty list if there isn't one.
#
# 2 courses with [[1, 0]] -> [0, 1]
#
# https://leetcode.com/problems/course-schedule-ii
# Press Cmd+B to run the tests.


def course_order(count, needs):
    left, opens = [0] * count, [[] for _ in range(count)]
    for a, b in needs: left[a] += 1; opens[b].append(a)
    order = [c for c in range(count) if not left[c]]
    for c in order:
        for a in opens[c]:
            left[a] -= 1
            if not left[a]: order.append(a)
    return order if len(order) == count else []


# ---- Tests ----


def check(count, needs):
    order = course_order(count, needs)
    assert sorted(order) == list(range(count)), f"{order} doesn't have every course once"
    for a, b in needs:
        assert order.index(b) < order.index(a), f"{b} has to come before {a} in {order}"


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    check(4, [[1, 0], [2, 0], [3, 1], [3, 2]])


def test_two_courses():
    check(2, [[1, 0]])


def test_no_rules():
    check(3, [])


def test_in_a_row_backwards():
    check(4, [[0, 1], [1, 2], [2, 3]])


def test_mixed():
    check(4, [[0, 3], [3, 1], [3, 2], [1, 2]])


def test_in_a_circle():
    assert plain(course_order(2, [[1, 0], [0, 1]])) == []


def test_partly_in_a_circle():
    assert plain(course_order(3, [[0, 1], [1, 0]])) == []


def test_a_circle_of_three():
    assert plain(course_order(3, [[0, 1], [1, 2], [2, 0]])) == []
