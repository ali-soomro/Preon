# Task Scheduler
#
# Each letter is a kind of task, and each task takes 1 minute. Between two tasks of
# the same kind there must be at least wait minutes, in which you can do other kinds
# or nothing. The order is up to you. Return the fewest minutes in which everything
# can be done.
#
# "AAABBB" with wait 2 -> 8: A B _ A B _ A B
#
# https://leetcode.com/problems/task-scheduler
# Press Cmd+B to run the tests.


def shortest_time(tasks, wait):
    from collections import Counter
    left = [n for _, n in Counter(tasks).most_common()]
    time = 0
    while left:
        k = min(len(left), wait + 1)
        for i in range(k): left[i] -= 1
        left = [n for n in left if n]
        time += wait + 1 if left else k
    return time


# ---- Tests ----


def test_example():
    assert shortest_time("AAABBB", 2) == 8


def test_no_waiting():
    assert shortest_time("AAABBB", 0) == 6


def test_no_gaps_needed():
    assert shortest_time("AAABBBCCDD", 2) == 10


def test_only_one_kind():
    assert shortest_time("AAA", 3) == 9


def test_one_task():
    assert shortest_time("A", 5) == 1


def test_one_most_common():
    assert shortest_time("AAAAAABCDEFG", 2) == 16


def test_the_order_given_isnt_best():
    assert shortest_time("ADBBAD", 1) == 6
