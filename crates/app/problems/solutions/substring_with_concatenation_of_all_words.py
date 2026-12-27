# Substring with Concatenation of All Words
#
# All the words have the same length. Find every position in the text where all of
# them follow each other directly, in any order, each used exactly as often as it's in
# the list. Return the positions in any order. There can be 20,000 words, so counting
# them all again at every position is too slow.
#
# "barfoothefoobarman" with ["foo", "bar"] -> [0, 9], for "barfoo" and "foobar"
#
# https://leetcode.com/problems/substring-with-concatenation-of-all-words
# Press Cmd+B to run the tests, which are in tests/test_substring_with_concatenation_of_all_words.py.


def find_all_words(text, words):
    from collections import Counter
    size, need, found = len(words[0]), Counter(words), []
    for offset in range(size):
        have, count = Counter(), 0
        for i in range(offset, len(text) - size + 1, size):
            word = text[i:i + size]; have[word] += 1; count += 1
            while have[word] > need[word]:
                first = i - (count - 1) * size
                have[text[first:first + size]] -= 1; count -= 1
            if count == len(words):
                first = i - (count - 1) * size
                found.append(first); have[text[first:first + size]] -= 1; count -= 1
    return found
