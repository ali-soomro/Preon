# Evaluate Division
#
# Each equation ["a", "b"] with its result 2.0 means that a / b = 2. Answer each
# question ["c", "d"] with the value of c / d, which can follow from several
# equations. The answer is -1 if it can't be worked out, or if a letter isn't in any
# equation.
#
# a / b = 2 and b / c = 3 -> a / c is 6, and b / a is 0.5
#
# https://leetcode.com/problems/evaluate-division
# Press Cmd+B to run the tests.


def divide(equations, results, questions):
    near = {}
    for (a, b), value in zip(equations, results): near.setdefault(a, {})[b] = value; near.setdefault(b, {})[a] = 1 / value
    def answer(a, b):
        if a not in near or b not in near: return -1.0
        found, waiting = {a: 1.0}, [a]
        for x in waiting:
            for y, value in near[x].items():
                if y not in found: found[y] = found[x] * value; waiting.append(y)
        return found.get(b, -1.0)
    return [answer(a, b) for a, b in questions]


# ---- Tests ----


def rounded(answer):
    # Tiny differences from rounding are fine.
    return [round(number, 5) for number in answer]


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(rounded(divide([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]))) == [6, 0.5, -1, 1, -1]


def test_other_way_round():
    assert plain(rounded(divide([["a", "b"]], [4.0], [["b", "a"], ["a", "b"]]))) == [0.25, 4]


def test_nothing_in_common():
    assert plain(rounded(divide([["a", "b"], ["c", "d"]], [2.0, 5.0], [["a", "d"], ["c", "d"]]))) == [-1, 5]


def test_through_a_shared_one():
    assert plain(rounded(divide([["a", "c"], ["b", "c"]], [6.0, 2.0], [["a", "b"]]))) == [3]


def test_long_way():
    assert plain(rounded(divide([["a", "b"], ["b", "c"], ["c", "d"], ["d", "e"]], [2.0, 2.0, 2.0, 2.0], [["a", "e"], ["e", "a"], ["d", "b"]]))) == [16, 0.0625, 0.25]


def test_longer_names():
    assert plain(rounded(divide([["ab", "bc"]], [1.5], [["ab", "bc"], ["a", "b"]]))) == [1.5, -1]


def test_in_a_circle():
    assert plain(rounded(divide([["a", "b"], ["b", "c"], ["a", "c"], ["d", "e"]], [2.0, 3.0, 6.0, 5.0], [["a", "d"]]))) == [-1]


def test_joined_later():
    assert plain(rounded(divide([["a", "b"], ["c", "d"], ["a", "c"]], [2.0, 5.0, 3.0], [["b", "d"]]))) == [7.5]
