# Course Schedule II
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return an order in which you can take them all. Any order
# that works is fine. Return an empty list if there isn't one.
#
# 2 courses with [[1, 0]] -> [0, 1]
#
# https://leetcode.com/problems/course-schedule-ii
# Press Cmd+B to run the tests, which are in tests/test_course_schedule_ii.py.


def course_order(count, needs):
    left, opens = [0] * count, [[] for _ in range(count)]
    for a, b in needs: left[a] += 1; opens[b].append(a)
    order = [c for c in range(count) if not left[c]]
    for c in order:
        for a in opens[c]:
            left[a] -= 1
            if not left[a]: order.append(a)
    return order if len(order) == count else []
