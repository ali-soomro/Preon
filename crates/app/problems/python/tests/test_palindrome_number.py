# Tests for palindrome_number.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from palindrome_number import is_palindrome


def test_example():
    assert is_palindrome(121) == True


def test_negative():
    assert is_palindrome(-121) == False


def test_ends_with_zero():
    assert is_palindrome(10) == False


def test_zero():
    assert is_palindrome(0) == True


def test_even_length():
    assert is_palindrome(1221) == True


def test_nearly():
    assert is_palindrome(1231) == False


def test_zeros_inside():
    assert is_palindrome(1000021) == False


def test_one_digit():
    assert is_palindrome(7) == True


def test_two_equal_digits():
    assert is_palindrome(33) == True


def test_negative_digit():
    assert is_palindrome(-7) == False


def test_only_zeros_after_the_first():
    assert is_palindrome(1000) == False


def test_biggest_possible_number():
    assert is_palindrome(2_147_483_647) == False


def test_backwards_its_too_big():
    assert is_palindrome(1_999_999_999) == False


def test_ten_digits():
    assert is_palindrome(1_234_554_321) == True


def test_random_1():
    assert is_palindrome(78988987) == True


def test_random_2():
    assert is_palindrome(78788787) == True


def test_random_3():
    assert is_palindrome(27000072) == True


def test_random_4():
    assert is_palindrome(3042403) == True


def test_random_5():
    assert is_palindrome(65611656) == True


def test_random_6():
    assert is_palindrome(94311349) == True


def test_random_7():
    assert is_palindrome(-17922971) == False


def test_random_8():
    assert is_palindrome(790975) == False


def test_random_9():
    assert is_palindrome(13188131) == True


def test_random_10():
    assert is_palindrome(-80900908) == False


def test_random_11():
    assert is_palindrome(11566511) == True


def test_random_12():
    assert is_palindrome(16355361) == True


def test_random_13():
    assert is_palindrome(2734372) == True


def test_random_14():
    assert is_palindrome(1138341) == False


def test_random_15():
    assert is_palindrome(-6202026) == False


def test_random_16():
    assert is_palindrome(4682864) == True


def test_random_17():
    assert is_palindrome(7285827) == True


def test_random_18():
    assert is_palindrome(98905) == False


def test_random_19():
    assert is_palindrome(60211206) == True


def test_random_20():
    assert is_palindrome(38144083) == False


def test_random_21():
    assert is_palindrome(45599544) == False


def test_random_22():
    assert is_palindrome(-9048409) == False


def test_random_23():
    assert is_palindrome(3543443) == False


def test_random_24():
    assert is_palindrome(-3651565) == False


def test_random_25():
    assert is_palindrome(23228232) == False


def test_every_call_starts_fresh():
    tests = [test_example, test_negative, test_ends_with_zero, test_zero, test_even_length, test_nearly,
             test_zeros_inside, test_one_digit, test_two_equal_digits, test_negative_digit,
             test_only_zeros_after_the_first, test_biggest_possible_number, test_backwards_its_too_big,
             test_ten_digits, test_random_1, test_random_2, test_random_3, test_random_4, test_random_5,
             test_random_6, test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
