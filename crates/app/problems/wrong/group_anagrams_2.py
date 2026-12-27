# Group Anagrams
#
# Put together the words that have exactly the same letters, each the same number of
# times. Return a list of groups. The groups, and the words in them, can be in any
# order.
#
# ["eat", "tan", "tea"] -> [["eat", "tea"], ["tan"]]
#
# https://leetcode.com/problems/group-anagrams
# Press Cmd+B to run the tests, which are in tests/test_group_anagrams.py.


def group_anagrams(words):
    found = {}
    for word in words: found.setdefault(''.join(sorted(word)), set()).add(word)
    return [list(g) for g in found.values()]
