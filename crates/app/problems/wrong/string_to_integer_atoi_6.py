# String to Integer (atoi)
#
# Read a whole number from the start of the text, without using int(). Skip spaces
# first. Then there may be one + or -. Then read digits until something else comes.
# Return 0 if there are none. A result below -2147483648 or above 2147483647 becomes
# that limit.
#
# "  -042abc" -> -42
#
# https://leetcode.com/problems/string-to-integer-atoi
# Press Cmd+B to run the tests.


def to_integer(text):
    text = text.lstrip(" ")
    sign = 1
    if text[:1] in ("-", "+"):
        sign = -1 if text[0] == "-" else 1
        text = text[1:]
    k = 0
    while k < len(text) and text[k].isdigit(): k += 1
    if k > 10: return -2**31 if sign < 0 else 2**31 - 1
    n = 0
    for c in text[:k]: n = n * 10 + ord(c) - 48
    return max(-2**31, min(2**31 - 1, sign * n))


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert to_integer("   -042") == -42


def test_plain():
    assert to_integer("42") == 42


def test_text_after_it():
    assert to_integer("1337c0d3") == 1337


def test_text_before_it():
    assert to_integer("words and 987") == 0


def test_two_signs():
    assert to_integer("+-12") == 0


def test_too_big():
    assert to_integer("99999999999") == 2147483647


def test_too_small():
    assert to_integer("-91283472332") == -2147483648


def test_empty():
    assert to_integer("") == 0


def test_plus():
    assert to_integer("+7") == 7


def test_sign_then_space():
    assert to_integer("- 5") == 0


def test_only_spaces():
    assert to_integer("   ") == 0


def test_only_a_sign():
    assert to_integer("-") == 0


def test_minus_and_then_plus():
    assert to_integer("-+12") == 0


def test_zero_and_then_something():
    assert to_integer("0-1") == 0
    assert to_integer("0 5") == 0


def test_just_too_big():
    assert to_integer("2147483648") == 2147483647


def test_many_zeros_first():
    assert to_integer("00000000012") == 12
