# Edit Distance
#
# An edit adds a letter, removes one, or replaces one with another. Return the fewest
# edits that turn the first text into the second.
#
# "horse" and "ros" -> 3: horse, rorse, rose, ros
#
# https://leetcode.com/problems/edit-distance
# Press Cmd+B to run the tests.


def fewest_edits(a,b):
    d=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i in range(len(a)):
        for j in range(len(b)): d[i+1][j+1]=d[i][j]+1 if a[i]==b[j] else max(d[i][j+1],d[i+1][j])
    return max(len(a),len(b))-d[-1][-1]


# ---- Tests ----


def test_example():
    assert fewest_edits("horse", "ros") == 3


def test_longer():
    assert fewest_edits("intention", "execution") == 5


def test_from_nothing():
    assert fewest_edits("", "abc") == 3


def test_to_nothing():
    assert fewest_edits("ab", "") == 2


def test_the_same():
    assert fewest_edits("same", "same") == 0


def test_one_replaced():
    assert fewest_edits("a", "b") == 1


def test_one_missing_at_the_start():
    assert fewest_edits("abcdef", "bcdef") == 1


def test_swapped_letters():
    assert fewest_edits("ab", "ba") == 2


def test_long_texts():
    assert fewest_edits("a" * 100, "b" * 100) == 100
