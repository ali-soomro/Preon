# Find the Index of the First Occurrence in a String
#
# Return the position where part first appears in the text, or -1 if it doesn't. Write
# the search yourself, without find, index or in.
#
# "sadbutsad" and "sad" -> 0
#
# https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
# Press Cmd+B to run the tests.


def find_text(t,p):
    lps=[0]*len(p)
    for i in range(1,len(p)):
        j=lps[i-1]
        while j and p[i]!=p[j]: j=lps[j-1]
        lps[i]=j+(p[i]==p[j])
    j=0
    for i,c in enumerate(t):
        if j and c!=p[j]: j=lps[j-1]
        if c==p[j]: j+=1
        if j==len(p): return i-j+1
    return -1


# ---- Tests ----


def test_example():
    assert find_text("sadbutsad", "sad") == 0


def test_not_there():
    assert find_text("leetcode", "leeto") == -1


def test_at_the_end():
    assert find_text("hello", "lo") == 3


def test_nearly_there_before():
    assert find_text("mississippi", "issip") == 4


def test_starts_again_inside():
    assert find_text("aaab", "aab") == 1


def test_too_long():
    assert find_text("a", "aaa") == -1


def test_all_of_it():
    assert find_text("abc", "abc") == 0


def test_nearly_there_twice():
    assert find_text("aabaab", "aaab") == -1
