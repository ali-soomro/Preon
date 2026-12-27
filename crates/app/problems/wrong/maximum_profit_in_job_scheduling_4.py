# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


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
