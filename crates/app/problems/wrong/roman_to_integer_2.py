# Roman to Integer
#
# Turn a Roman number into an ordinary one. I is 1, V 5, X 10, L 50, C 100, D 500 and
# M 1000. Letters are added up, but a smaller letter just before a bigger one is taken
# away instead: IV is 4 and CM is 900.
#
# "MCMXCIV" -> 1994
#
# https://leetcode.com/problems/roman-to-integer
# Press Cmd+B to run the tests.


def from_roman(t):
    v=dict(I=1,V=5,X=10,L=50,C=100,D=500,M=1000); two=dict(IV=4,IX=9,XL=40,XC=90,CM=900)
    i=s=0
    while i<len(t):
        if t[i:i+2] in two: s+=two[t[i:i+2]]; i+=2
        else: s+=v[t[i]]; i+=1
    return s


# ---- Tests ----


def test_example():
    assert from_roman("MCMXCIV") == 1994


def test_adding_only():
    assert from_roman("LVIII") == 58


def test_three():
    assert from_roman("III") == 3


def test_four():
    assert from_roman("IV") == 4


def test_forty_nine():
    assert from_roman("XLIX") == 49


def test_one_letter():
    assert from_roman("D") == 500


def test_the_biggest():
    assert from_roman("MMMCMXCIX") == 3999


def test_four_hundred():
    assert from_roman("CDXLIV") == 444
