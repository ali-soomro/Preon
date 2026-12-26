# Minimum Genetic Mutation
#
# A gene is eight letters, each A, C, G or T. One change replaces one letter, and the
# result must be in the bank. Return the fewest changes that turn start into end, or
# -1 if there's no way. The start needn't be in the bank.
#
# https://leetcode.com/problems/minimum-genetic-mutation
# Press Cmd+B to run the tests.


def fewest_changes(s,e,bank):
    seen=set()
    def go(g):
        if g==e: return 0
        seen.add(g)
        for b in bank:
            if b not in seen and sum(x!=y for x,y in zip(g,b))==1:
                r=go(b)
                if r!=-1: return r+1
        return -1
    return go(s)


# ---- Tests ----


def test_example():
    assert fewest_changes("AACCGGTT", "AAACGGTA", ["AACCGGTA", "AACCGCTA", "AAACGGTA"]) == 2


def test_one_change():
    assert fewest_changes("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1


def test_end_not_in_the_bank():
    assert fewest_changes("AACCGGTT", "AACCGGTA", []) == -1


def test_missing_step():
    assert fewest_changes("AAAAACCC", "AACCCCCC", ["AACCCCCC"]) == -1


def test_three_changes():
    assert fewest_changes("AAAAACCC", "AACCCCCC", ["AAAACCCC", "AAACCCCC", "AACCCCCC"]) == 3


def test_the_long_way_round():
    assert fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CCAAAAAA"]) == 3


def test_two_ways():
    assert fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CAAAAAAA", "CCAAAAAA"]) == 2
