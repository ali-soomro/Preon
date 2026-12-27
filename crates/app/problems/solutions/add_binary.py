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
    return bin(int(first, 2) + int(second, 2))[2:]
