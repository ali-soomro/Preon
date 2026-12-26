# First Bad Version
#
# Versions are numbered 1 to n. From one version on, all of them are bad.
# is_bad(version) tells you whether one is. Return the first bad version, asking as
# few times as you can.
#
# n = 5 with 4 and 5 bad -> 4
#
# https://leetcode.com/problems/first-bad-version
# Press Cmd+B to run the tests.


def first_bad(n, is_bad):
    lo, hi = 1, n
    while lo <= hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            if mid == 1 or not is_bad(mid - 1):
                return mid
            hi = mid - 1
        else:
            lo = mid + 1


# ---- Tests ----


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
