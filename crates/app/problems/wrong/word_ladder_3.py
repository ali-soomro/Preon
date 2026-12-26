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
# Press Cmd+B to run the tests.


def ladder(begin, end, words):
    def d(a, b): return sum(x != y for x, y in zip(a, b))
    if end not in words: return 0
    q, seen = [(begin, 1)], {begin}
    for w, n in q:
        if w == end: return n
        for x in words:
            if x not in seen and d(w, x) == 1 and d(x, end) <= d(w, end):
                seen.add(x); q.append((x, n + 1))
    return 0


# ---- Tests ----


def test_example():
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5


def test_end_not_in_the_list():
    assert ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0


def test_one_change():
    assert ladder("a", "c", ["a", "b", "c"]) == 2


def test_no_route():
    assert ladder("abc", "xyz", ["abd", "xyz"]) == 0


def test_shortest_not_first():
    assert ladder("aa", "bb", ["ac", "cc", "cb", "ab", "bb"]) == 3


def test_places_matter():
    assert ladder("ab", "ca", ["ca"]) == 0


def test_a_step_away_first():
    assert ladder("bca", "bbc", ["aca", "acb", "bcb", "acc", "abc", "bbc"]) == 5
