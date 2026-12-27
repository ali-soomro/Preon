# Minimum Genetic Mutation
#
# A gene is eight letters, each A, C, G or T. One change replaces one letter, and the
# result must be in the bank. Return the fewest changes that turn start into end, or
# -1 if there's no way. The start needn't be in the bank.
#
# https://leetcode.com/problems/minimum-genetic-mutation
# Press Cmd+B to run the tests, which are in tests/test_minimum_genetic_mutation.py.


def fewest_changes(start, end, bank):
    steps, waiting = {start: 0}, [start]
    for gene in waiting:
        if gene == end: return steps[gene]
        for other in bank:
            if other not in steps and sum(a != b for a, b in zip(gene, other)) == 1: steps[other] = steps[gene] + 1; waiting.append(other)
    return -1
