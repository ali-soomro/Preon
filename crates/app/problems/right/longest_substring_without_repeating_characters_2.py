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
    seen, start, best = set(), 0, 0
    for i, c in enumerate(text):
        while c in seen:
            seen.remove(text[start])
            start += 1
        seen.add(c)
        best = max(best, i - start + 1)
    return best
