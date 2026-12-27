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
# Press Cmd+B to run the tests, which are in tests/test_evaluate_division.py.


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
