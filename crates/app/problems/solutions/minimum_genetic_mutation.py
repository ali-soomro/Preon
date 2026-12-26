# Minimum Genetic Mutation
#
# A gene is eight letters, each A, C, G or T. One change replaces one letter, and the
# result must be in the bank. Return the fewest changes that turn start into end, or
# -1 if there's no way. The start needn't be in the bank.
#
# https://leetcode.com/problems/minimum-genetic-mutation
# Press Cmd+B to run the tests.


def fewest_changes(start, end, bank):
    steps, waiting = {start: 0}, [start]
    for gene in waiting:
        if gene == end: return steps[gene]
        for other in bank:
            if other not in steps and sum(a != b for a, b in zip(gene, other)) == 1: steps[other] = steps[gene] + 1; waiting.append(other)
    return -1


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
