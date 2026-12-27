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
    best = [0]
    for i, (s, e, p) in enumerate(jobs):
        j = i - 1
        while j >= 0 and jobs[j][1] > s:
            j -= 1
        best.append(max(best[-1], best[j + 1] + p))
    return best[-1]
