# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


def best_profit(starts, ends, profits):
    jobs = sorted(zip(ends, starts, profits))
    best = []
    for i, (e, s, p) in enumerate(jobs):
        prev = 0
        for j in range(i - 1, -1, -1):
            if jobs[j][0] <= s:
                prev = best[j]
                break
        best.append(prev + p)
    return max(best)
