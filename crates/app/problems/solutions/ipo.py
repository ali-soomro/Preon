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
# Press Cmd+B to run the tests.


def best_capital(k, capital, profits, needs):
    import heapq
    waiting, ready, i = sorted(zip(needs, profits)), [], 0
    for _ in range(k):
        while i < len(waiting) and waiting[i][0] <= capital: heapq.heappush(ready, -waiting[i][1]); i += 1
        if not ready: break
        capital -= heapq.heappop(ready)
    return capital


# ---- Tests ----


def test_example():
    assert best_capital(2, 0, [1, 2, 3], [0, 1, 1]) == 4


def test_one_leads_to_the_next():
    assert best_capital(3, 0, [1, 2, 3], [0, 1, 2]) == 6


def test_cant_start():
    assert best_capital(2, 0, [5], [1]) == 0


def test_fewer_projects_than_k():
    assert best_capital(10, 1, [1], [0]) == 2


def test_the_best_of_those_you_can_do():
    assert best_capital(1, 0, [1, 5, 9], [0, 0, 3]) == 5


def test_none_allowed():
    assert best_capital(0, 7, [1], [0]) == 7


def test_an_old_one_later():
    assert best_capital(3, 0, [2, 3, 1], [0, 0, 4]) == 6


def test_many_projects():
    assert best_capital(40_000, 0, [1] * 40_000, list(range(40_000))) == 40_000
