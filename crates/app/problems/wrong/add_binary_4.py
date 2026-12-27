# Add Binary
#
# Both texts are numbers written with only 0 and 1. Return their sum, written the same
# way. Try it without turning them into ordinary numbers.
#
# "11" and "1" -> "100", because 3 + 1 = 4
#
# https://leetcode.com/problems/add-binary
# Press Cmd+B to run the tests, which are in tests/test_add_binary.py.


def add_binary(first, second):
    i, j, carry, out = len(first) - 1, len(second) - 1, 0, ""
    while (i >= 0 and j >= 0) or carry:
        total = carry
        if i >= 0:
            total += int(first[i])
        if j >= 0:
            total += int(second[j])
        out = str(total % 2) + out
        carry = total // 2
        i, j = i - 1, j - 1
    return out
