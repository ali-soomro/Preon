# Add Binary
#
# Both texts are numbers written with only 0 and 1. Return their sum, written the same
# way. Try it without turning them into ordinary numbers.
#
# "11" and "1" -> "100", because 3 + 1 = 4
#
# https://leetcode.com/problems/add-binary
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert add_binary("11", "1") == "100"


def test_carrying():
    assert add_binary("1010", "1011") == "10101"


def test_zeros():
    assert add_binary("0", "0") == "0"


def test_different_lengths():
    assert add_binary("1", "11111") == "100000"


def test_long_numbers():
    assert add_binary("1" * 300, "1") == "1" + "0" * 300


def test_one_and_one_and_one():
    assert add_binary("11", "11") == "110"


def test_one_is_much_longer():
    assert add_binary("1010", "1") == "1011"
    assert add_binary("1", "1010") == "1011"
