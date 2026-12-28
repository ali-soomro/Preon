# Tests for string_to_integer_atoi.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from string_to_integer_atoi import to_integer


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


def test_biggest_that_fits():
    assert to_integer("2147483647") == 2147483647


def test_smallest_that_fits():
    assert to_integer("-2147483648") == -2147483648


def test_just_too_small():
    assert to_integer("-2147483649") == -2147483648


def test_very_many_digits():
    assert to_integer("-" + "9" * 100) == -2147483648


def test_not_a_whole_number():
    assert to_integer("3.99") == 3


def test_letters_after_the_spaces():
    assert to_integer("  a1") == 0


def test_zero():
    assert to_integer("0") == 0


def test_random_1():
    assert to_integer(' - 0059-3') == 0


def test_random_2():
    assert to_integer('x96096') == 0


def test_random_3():
    assert to_integer('--009328336577787') == 0


def test_random_4():
    assert to_integer('002147483645+') == 2147483645


def test_random_5():
    assert to_integer('x90abc') == 0


def test_random_6():
    assert to_integer(' x2147483647+') == 0


def test_random_7():
    assert to_integer('-7691.5') == -7691


def test_random_8():
    assert to_integer('-2063254713022') == -2147483648


def test_random_9():
    assert to_integer('   77367') == 77367


def test_random_10():
    assert to_integer('-0034abc') == -34


def test_random_11():
    assert to_integer('   0033abc') == 33


def test_random_12():
    assert to_integer('   93378') == 93378


def test_random_13():
    assert to_integer('   -9898690224826abc') == -2147483648


def test_random_14():
    assert to_integer('8725010042918') == 2147483647


def test_random_15():
    assert to_integer('-7906557298735 7') == -2147483648


def test_random_16():
    assert to_integer('   -002147483645-3') == -2147483645


def test_random_17():
    assert to_integer('-6553149511156') == -2147483648


def test_random_18():
    assert to_integer('   2147483650+') == 2147483647


def test_random_19():
    assert to_integer('80') == 80


def test_random_20():
    assert to_integer('   21-3') == 21


def test_random_21():
    assert to_integer('   -97652 7') == -97652


def test_random_22():
    assert to_integer(' 3-3') == 3


def test_random_23():
    assert to_integer('79059.5') == 79059


def test_random_24():
    assert to_integer(' 0014720') == 14720


def test_random_25():
    assert to_integer('-9446626341495-3') == -2147483648


def test_every_call_starts_fresh():
    tests = [test_example, test_plain, test_text_after_it, test_text_before_it, test_two_signs,
             test_too_big, test_too_small, test_empty, test_plus, test_sign_then_space,
             test_only_spaces, test_only_a_sign, test_minus_and_then_plus, test_zero_and_then_something,
             test_just_too_big, test_many_zeros_first, test_biggest_that_fits, test_smallest_that_fits,
             test_just_too_small, test_not_a_whole_number, test_letters_after_the_spaces, test_zero,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
