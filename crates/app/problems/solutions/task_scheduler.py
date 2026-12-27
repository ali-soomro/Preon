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
# Press Cmd+B to run the tests, which are in tests/test_task_scheduler.py.


def shortest_time(tasks, wait):
    counts = [tasks.count(t) for t in set(tasks)]
    return max(len(tasks), (max(counts) - 1) * (wait + 1) + counts.count(max(counts)))
