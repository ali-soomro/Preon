# Summary Ranges
#
# The numbers are in order and all different. Describe them as briefly as you can:
# write "2->5" for numbers that follow each other, from the first to the last, and
# just "7" for one on its own. Return the texts in order.
#
# [0, 1, 2, 4, 5, 7] -> ["0->2", "4->5", "7"]
#
# https://leetcode.com/problems/summary-ranges
# Press Cmd+B to run the tests.


def describe(n):
    out=[]; s=None
    for i,x in enumerate(n):
        if not s: s=x
        if i+1==len(n) or n[i+1]!=x+1: out.append(str(x) if s==x else f"{s}->{x}"); s=None
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(describe([0, 1, 2, 4, 5, 7])) == ["0->2", "4->5", "7"]


def test_singles_in_between():
    assert plain(describe([0, 2, 3, 4, 6, 8, 9])) == ["0", "2->4", "6", "8->9"]


def test_empty_list():
    assert plain(describe([])) == []


def test_one_number():
    assert plain(describe([5])) == ["5"]


def test_one_range():
    assert plain(describe([1, 2, 3])) == ["1->3"]


def test_negative_numbers():
    assert plain(describe([-3, -2, 0])) == ["-3->-2", "0"]
