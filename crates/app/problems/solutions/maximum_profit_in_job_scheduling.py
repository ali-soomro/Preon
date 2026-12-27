# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


def best_profit(starts, ends, profits):
    from bisect import bisect_right
    best_ends, best = [0], [0]
    for end, start, profit in sorted(zip(ends, starts, profits)):
        total = best[bisect_right(best_ends, start) - 1] + profit
        if total > best[-1]: best_ends.append(end); best.append(total)
    return best[-1]
