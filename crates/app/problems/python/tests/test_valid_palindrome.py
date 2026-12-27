# Tests for valid_palindrome.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from valid_palindrome import is_palindrome


def test_example():
    assert is_palindrome("A man, a plan, a canal: Panama") == True


def test_not_one():
    assert is_palindrome("race a car") == False


def test_nothing_counts():
    assert is_palindrome(" ,.") == True


def test_digits_count():
    assert is_palindrome("0P") == False


def test_one_letter():
    assert is_palindrome("a") == True


def test_even_length():
    assert is_palindrome("No on!") == True


def test_underscore_doesnt_count():
    assert is_palindrome("ab_a") == True


def test_only_the_middle_differs():
    assert is_palindrome("abcxba") == False


def test_one_symbol():
    assert is_palindrome("!") == True


def test_two_letters():
    assert is_palindrome("ab") == False


def test_symbols_on_one_side():
    assert is_palindrome("aba...") == True


def test_digits():
    assert is_palindrome("12:21") == True


def test_random_1():
    assert is_palindrome('11a ,c, A11') == True


def test_random_2():
    assert is_palindrome('aacAA') == True


def test_random_3():
    assert is_palindrome('1b ,x, B1') == True


def test_random_4():
    assert is_palindrome('y   ,,   A') == False


def test_random_5():
    assert is_palindrome('AbA,11,aBa') == True


def test_random_6():
    assert is_palindrome('B1AaBcbAa1b') == True


def test_random_7():
    assert is_palindrome(' , B c b , ') == True


def test_random_8():
    assert is_palindrome(' baBcxAB ') == False


def test_random_9():
    assert is_palindrome(',2A,b11B,aA,') == False


def test_random_10():
    assert is_palindrome('  Aca  ') == True


def test_random_11():
    assert is_palindrome(' aA ') == True


def test_random_12():
    assert is_palindrome('BbBcbBb') == True


def test_random_13():
    assert is_palindrome(',11y') == False


def test_random_14():
    assert is_palindrome(',,b abBy B,,') == False


def test_random_15():
    assert is_palindrome('AacAa') == True


def test_random_16():
    assert is_palindrome(',aacAA,') == True


def test_random_17():
    assert is_palindrome(' B bbcBB b ') == True


def test_random_18():
    assert is_palindrome('a1,1BBcbb1,1A') == True


def test_random_19():
    assert is_palindrome('yca') == False


def test_random_20():
    assert is_palindrome('1BBcby1') == False


def test_random_21():
    assert is_palindrome('Bx  Bb') == False


def test_random_22():
    assert is_palindrome('Ab11c112a') == False


def test_random_23():
    assert is_palindrome('2111') == False


def test_random_24():
    assert is_palindrome('1,y c A,1') == False


def test_random_25():
    assert is_palindrome(',b ay B,') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_not_one, test_nothing_counts, test_digits_count, test_one_letter,
             test_even_length, test_underscore_doesnt_count, test_only_the_middle_differs,
             test_one_symbol, test_two_letters, test_symbols_on_one_side, test_digits, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
