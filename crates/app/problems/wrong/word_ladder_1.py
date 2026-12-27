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
    from collections import Counter
    q, seen = [(begin, 1)], {begin}
    for w, n in q:
        if w == end: return n
        for x in words:
            if x not in seen and sum((Counter(w) - Counter(x)).values()) == 1:
                seen.add(x); q.append((x, n + 1))
    return 0
