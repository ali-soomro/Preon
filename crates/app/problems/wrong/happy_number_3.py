# Happy Number
#
# Square each digit of the number and add up the squares. Do the same with the result,
# again and again. Return True if you reach 1, and False if it goes round in circles
# forever.
#
# 19 -> True: 1 + 81 = 82, 64 + 4 = 68, 36 + 64 = 100, 1
#
# https://leetcode.com/problems/happy-number
# Press Cmd+B to run the tests.


def is_happy(n):
    while n!=1:
        m=sum(int(c)**2 for c in str(n))
        if m>=n and n>9: return False
        if n==4: return False
        n=m
    return True


# ---- Tests ----


def test_example():
    assert is_happy(19) == True


def test_in_circles():
    assert is_happy(2) == False


def test_already_one():
    assert is_happy(1) == True


def test_seven():
    assert is_happy(7) == True


def test_four():
    assert is_happy(4) == False


def test_with_zeros():
    assert is_happy(100) == True


def test_longer():
    assert is_happy(1_111_111) == True


def test_three():
    assert is_happy(3) == False
