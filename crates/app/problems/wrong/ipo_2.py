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
    for profit, need in sorted(zip(profits, needs), reverse=True):
        if need <= capital and k: capital += profit; k -= 1
    return capital
