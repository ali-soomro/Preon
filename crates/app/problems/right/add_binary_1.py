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
    i, j, carry, out = len(first) - 1, len(second) - 1, 0, []
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += int(first[i])
            i -= 1
        if j >= 0:
            total += int(second[j])
            j -= 1
        out.append(str(total % 2))
        carry = total // 2
    return "".join(reversed(out))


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
