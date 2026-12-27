# Word Ladder
#
# Get from the first word to the last by changing one letter at a time. Every word on
# the way, and the last one, must be in the list. Return how many words the shortest
# route has, counting both ends, or 0 if there isn't one.
#
# "hit" to "cog" with ["hot", "dot", "dog", "lot", "log", "cog"] -> 5: hit, hot, dot,
# dog, cog
#
# https://leetcode.com/problems/word-ladder
# Press Cmd+B to run the tests, which are in tests/test_word_ladder.py.


def ladder(begin, end, words):
    left, now, count = set(words), {begin}, 1
    while now:
        if end in now: return count
        left -= now
        now = {w for w in left for x in now if sum(a != b for a, b in zip(w, x)) == 1}; count += 1
    return 0
