# Longest Substring Without Repeating Characters
#
# Return the length of the longest piece of the text in which no character appears
# twice. The piece must be unbroken. It must be quick for long texts too.
#
# "abcabcbb" -> 3, from "abc"
#
# https://leetcode.com/problems/longest-substring-without-repeating-characters
# Press Cmd+B to run the tests, which are in tests/test_longest_substring_without_repeating_characters.py.


def longest(text):
    seen, best = set(), 0
    for c in text:
        if c in seen:
            seen = set()
        seen.add(c)
        best = max(best, len(seen))
    return best
