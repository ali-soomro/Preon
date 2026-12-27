# Tests for first_bad_version.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from first_bad_version import first_bad


def test_example():
    assert first_bad(5, lambda version: version >= 4) == 4


def test_only_one():
    assert first_bad(1, lambda version: True) == 1


def test_all_bad():
    assert first_bad(10, lambda version: version >= 1) == 1


def test_only_the_last():
    assert first_bad(10, lambda version: version >= 10) == 10


def test_few_questions():
    asked = []
    def is_bad(version):
        asked.append(version)
        return version >= 1_702_766
    assert first_bad(2_000_000, is_bad) == 1_702_766
    assert len(asked) < 60, f"asked {len(asked)} times"


def test_every_place():
    for n in range(1, 20):
        for bad in range(1, n + 1):
            assert first_bad(n, lambda version: version >= bad) == bad


def test_very_many():
    assert first_bad(2_147_483_647, lambda version: version >= 2_000_000_000) == 2_000_000_000


def test_two_versions():
    assert first_bad(2, lambda version: version >= 2) == 2


def test_random_1():
    assert first_bad(7, lambda version: version >= 4) == 4


def test_random_2():
    assert first_bad(275, lambda version: version >= 213) == 213


def test_random_3():
    assert first_bad(159, lambda version: version >= 64) == 64


def test_random_4():
    assert first_bad(134, lambda version: version >= 84) == 84


def test_random_5():
    assert first_bad(181, lambda version: version >= 147) == 147


def test_random_6():
    assert first_bad(168, lambda version: version >= 118) == 118


def test_random_7():
    assert first_bad(159, lambda version: version >= 6) == 6


def test_random_8():
    assert first_bad(118, lambda version: version >= 68) == 68


def test_random_9():
    assert first_bad(56, lambda version: version >= 33) == 33


def test_random_10():
    assert first_bad(85, lambda version: version >= 30) == 30


def test_random_11():
    assert first_bad(40, lambda version: version >= 38) == 38


def test_random_12():
    assert first_bad(128, lambda version: version >= 124) == 124


def test_random_13():
    assert first_bad(277, lambda version: version >= 165) == 165


def test_random_14():
    assert first_bad(179, lambda version: version >= 51) == 51


def test_random_15():
    assert first_bad(89, lambda version: version >= 49) == 49


def test_random_16():
    assert first_bad(137, lambda version: version >= 17) == 17


def test_random_17():
    assert first_bad(40, lambda version: version >= 32) == 32


def test_random_18():
    assert first_bad(271, lambda version: version >= 32) == 32


def test_random_19():
    assert first_bad(93, lambda version: version >= 80) == 80


def test_random_20():
    assert first_bad(199, lambda version: version >= 130) == 130


def test_random_21():
    assert first_bad(167, lambda version: version >= 124) == 124


def test_random_22():
    assert first_bad(201, lambda version: version >= 178) == 178


def test_random_23():
    assert first_bad(200, lambda version: version >= 43) == 43


def test_random_24():
    assert first_bad(122, lambda version: version >= 93) == 93


def test_random_25():
    assert first_bad(246, lambda version: version >= 143) == 143


def test_every_call_starts_fresh():
    tests = [test_example, test_only_one, test_all_bad, test_only_the_last, test_two_versions,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
