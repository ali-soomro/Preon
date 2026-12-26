# Accounts Merge
#
# Each account is a list: a name, and then email addresses. Two accounts belong to the
# same person if they share an address, also by way of other accounts. The same name
# alone isn't enough. Return one account per person: the name, then all their
# addresses in alphabetical order. The people can be in any order.
#
# https://leetcode.com/problems/accounts-merge
# Press Cmd+B to run the tests.


def merge_accounts(accounts):
    near, names = {}, {}
    for name, first, *rest in accounts:
        near.setdefault(first, [])
        names[first] = name
        for e in rest:
            near[first].append(e)
            near.setdefault(e, [])
            names[e] = name
    seen, out = set(), []
    for e in near:
        if e in seen:
            continue
        seen.add(e)
        group = [e]
        for x in group:
            for o in near[x]:
                if o not in seen:
                    seen.add(o)
                    group.append(o)
        out.append([names[e]] + sorted(group))
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    accounts = [["John", "john1@x", "john2@x"], ["John", "john1@x", "john3@x"], ["Mary", "mary@x"], ["John", "other@x"]]
    assert plain(sorted(merge_accounts(accounts))) == [["John", "john1@x", "john2@x", "john3@x"], ["John", "other@x"], ["Mary", "mary@x"]]


def test_nothing_shared():
    assert plain(sorted(merge_accounts([["A", "a@x"], ["B", "b@x"]]))) == [["A", "a@x"], ["B", "b@x"]]


def test_by_way_of_another():
    assert plain(sorted(merge_accounts([["A", "1@x", "2@x"], ["A", "3@x", "4@x"], ["A", "2@x", "3@x"]]))) == [["A", "1@x", "2@x", "3@x", "4@x"]]


def test_same_address_twice():
    assert plain(sorted(merge_accounts([["A", "b@x", "a@x", "b@x"]]))) == [["A", "a@x", "b@x"]]


def test_one_joins_several():
    assert plain(merge_accounts([["A", "1@x", "5@x"], ["A", "2@x"], ["A", "3@x"], ["A", "1@x", "2@x", "3@x"], ["A", "4@x", "5@x"]])) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]
