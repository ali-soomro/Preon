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
    size = max(len(first), len(second))
    first, second = first.zfill(size), second.zfill(size)
    carry, out = 0, ""
    for a, b in zip(reversed(first), reversed(second)):
        total = int(a) + int(b) + carry
        if total >= 2:
            out = "0" + out
            carry = 1
        else:
            out = str(total) + out
            carry = 0
    return "1" + out if carry else out
