# Find All Anagrams in a String
#
# Return every position in the text where a rearrangement of the word starts, from
# first to last. It must be quick for long texts too.
#
# "cbaebabacd" and "abc" -> [0, 6], for "cba" and "bac"
#
# https://leetcode.com/problems/find-all-anagrams-in-a-string
# Press Cmd+B to run the tests.


def find_anagrams(text, word):
    need = {}
    for c in word:
        need[c] = need.get(c, 0) + 1
    missing, out = len(word), []
    for i, c in enumerate(text):
        if need.get(c, 0) > 0:
            missing -= 1
        need[c] = need.get(c, 0) - 1
        if i >= len(word):
            old = text[i - len(word)]
            if need[old] >= 0:
                missing += 1
            need[old] += 1
        if missing == 0:
            out.append(i - len(word) + 1)
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(find_anagrams("cbaebabacd", "abc")) == [0, 6]


def test_overlapping():
    assert plain(find_anagrams("abab", "ab")) == [0, 1, 2]


def test_none():
    assert plain(find_anagrams("hello", "xyz")) == []


def test_word_is_longer():
    assert plain(find_anagrams("a", "ab")) == []


def test_repeated_letter():
    assert plain(find_anagrams("baa", "aa")) == [1]


def test_long_text():
    assert plain(find_anagrams("ab" * 30_000, "ab" * 10_000)) == list(range(40_001))


def test_how_often_matters():
    assert plain(find_anagrams("accbb", "bbc")) == [2]


def test_same_length():
    assert plain(find_anagrams("ba", "ab")) == [0]
