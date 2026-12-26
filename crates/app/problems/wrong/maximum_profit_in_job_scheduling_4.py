# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests.


def best_profit(starts, ends, profits):
    jobs = sorted(zip(starts, ends, profits))
    n = len(jobs)
    best = [0] * n
    for i in range(n - 1, -1, -1):
        nxt = 0
        for j in range(i + 1, n):
            if jobs[j][0] >= jobs[i][1]:
                nxt = best[j]
                break
        best[i] = jobs[i][2] + nxt
    return max(best)


# ---- Tests ----


def test_example():
    assert best_profit([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120


def test_several_jobs():
    assert best_profit([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150


def test_all_overlap():
    assert best_profit([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6


def test_not_in_order():
    assert best_profit([5, 1], [6, 2], [3, 4]) == 7


def test_one_job():
    assert best_profit([1], [2], [9]) == 9


def test_many_jobs():
    assert best_profit(list(range(400)), [start + 2 for start in range(400)], [1] * 400) == 200


def test_an_early_big_one():
    assert best_profit([1, 1, 5], [2, 4, 6], [9, 1, 5]) == 14
