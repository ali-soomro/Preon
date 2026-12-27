# IPO
#
# You can do at most k projects, one after another. Project i needs a capital of
# needs[i] before you can start it, and adds profits[i] to your capital. Doing it
# doesn't use up the capital it needs. Each project can be done once. Return the
# biggest capital you can end up with. There can be very many projects, so looking
# through all of them each time is too slow.
#
# k = 2, capital 0, profits [1, 2, 3] and needs [0, 1, 1] -> 4
#
# https://leetcode.com/problems/ipo
# Press Cmd+B to run the tests, which are in tests/test_ipo.py.


def best_capital(k, capital, profits, needs):
    import heapq
    waiting, ready, i = sorted(zip(needs, profits)), [], 0
    for _ in range(k):
        while i < len(waiting) and waiting[i][0] <= capital: heapq.heappush(ready, -waiting[i][1]); i += 1
        if not ready: break
        capital -= heapq.heappop(ready)
    return capital
