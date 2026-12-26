# Group Anagrams
#
# Put together the words that have exactly the same letters, each the same number of
# times. Return a list of groups. The groups, and the words in them, can be in any
# order.
#
# ["eat", "tan", "tea"] -> [["eat", "tea"], ["tan"]]
#
# https://leetcode.com/problems/group-anagrams
# Press Cmd+B to run the tests.


def group_anagrams(words):
    found = {}
    for word in words: found.setdefault(''.join(sorted(word)), set()).add(word)
    return [list(g) for g in found.values()]


# ---- Tests ----


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]


def test_one_word():
    assert groups(group_anagrams(["a"])) == [["a"]]


def test_empty_text():
    assert groups(group_anagrams([""])) == [[""]]


def test_how_often_matters():
    assert groups(group_anagrams(["aab", "abb", "baa"])) == [["aab", "baa"], ["abb"]]


def test_the_same_word_twice():
    assert groups(group_anagrams(["x", "y", "x"])) == [["x", "x"], ["y"]]


def test_nothing_together():
    assert groups(group_anagrams(["ab", "abc", "c"])) == [["ab"], ["abc"], ["c"]]


def test_many_letters():
    assert groups(group_anagrams(["b" * 11 + "c", "b" + "c" * 11])) == [["b" * 11 + "c"], ["b" + "c" * 11]]


def test_other_letters_with_the_same_sum():
    assert groups(group_anagrams(["ad", "bc"])) == [["ad"], ["bc"]]
