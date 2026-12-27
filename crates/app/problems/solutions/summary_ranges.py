# Summary Ranges
#
# The numbers are in order and all different. Describe them as briefly as you can:
# write "2->5" for numbers that follow each other, from the first to the last, and
# just "7" for one on its own. Return the texts in order. The numbers can be as small
# and as big as fits in 32 bits.
#
# [0, 1, 2, 4, 5, 7] -> ["0->2", "4->5", "7"]
#
# https://leetcode.com/problems/summary-ranges
# Press Cmd+B to run the tests, which are in tests/test_summary_ranges.py.


def describe(numbers):
    answer, i = [], 0
    while i < len(numbers):
        j = i
        while j + 1 < len(numbers) and numbers[j + 1] == numbers[j] + 1: j += 1
        answer.append(str(numbers[i]) if i == j else f"{numbers[i]}->{numbers[j]}"); i = j + 1
    return answer
