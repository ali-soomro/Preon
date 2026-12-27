# Tests for reverse_bits.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from reverse_bits import reverse_bits


def test_example():
    assert reverse_bits(43261596) == 964176192


def test_nearly_all_ones():
    assert reverse_bits(4294967293) == 3221225471


def test_zero():
    assert reverse_bits(0) == 0


def test_one():
    assert reverse_bits(1) == 2 ** 31


def test_only_the_first():
    assert reverse_bits(2 ** 31) == 1


def test_all_ones():
    assert reverse_bits(2 ** 32 - 1) == 2 ** 32 - 1


def test_two():
    assert reverse_bits(2) == 1_073_741_824


def test_first_half():
    assert reverse_bits(4_294_901_760) == 65_535


def test_every_other_one():
    assert reverse_bits(2_863_311_530) == 1_431_655_765


def test_same_in_both_directions():
    assert reverse_bits(2_147_483_649) == 2_147_483_649


def test_one_byte():
    assert reverse_bits(255) == 4_278_190_080


def test_random_1():
    assert reverse_bits(663951626) == 1352190436


def test_random_2():
    assert reverse_bits(4093184823) == 3973095375


def test_random_3():
    assert reverse_bits(2059841597) == 3154994014


def test_random_4():
    assert reverse_bits(2842785877) == 2854129301


def test_random_5():
    assert reverse_bits(203676880) == 188466224


def test_random_6():
    assert reverse_bits(48330) == 1396506624


def test_random_7():
    assert reverse_bits(549078939) == 3655490820


def test_random_8():
    assert reverse_bits(4) == 536870912


def test_random_9():
    assert reverse_bits(931377109) == 2885009900


def test_random_10():
    assert reverse_bits(863524558) == 1936334540


def test_random_11():
    assert reverse_bits(1259309818) == 1599205586


def test_random_12():
    assert reverse_bits(3608905280) == 39966955


def test_random_13():
    assert reverse_bits(62313) == 2530148352


def test_random_14():
    assert reverse_bits(50223) == 4095934464


def test_random_15():
    assert reverse_bits(99) == 3321888768


def test_random_16():
    assert reverse_bits(1687600338) == 1262315814


def test_random_17():
    assert reverse_bits(11) == 3489660928


def test_random_18():
    assert reverse_bits(91) == 3657433088


def test_random_19():
    assert reverse_bits(1125769760) == 71801026


def test_random_20():
    assert reverse_bits(216) == 452984832


def test_random_21():
    assert reverse_bits(3277649619) == 3413064387


def test_random_22():
    assert reverse_bits(12747) == 3549167616


def test_random_23():
    assert reverse_bits(470505934) == 1939525688


def test_random_24():
    assert reverse_bits(1665722234) == 1592201926


def test_random_25():
    assert reverse_bits(713024488) == 398982740


def test_every_call_starts_fresh():
    tests = [test_example, test_nearly_all_ones, test_zero, test_one, test_only_the_first,
             test_all_ones, test_two, test_first_half, test_every_other_one,
             test_same_in_both_directions, test_one_byte, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
