# Accounts Merge
#
# Each account is a list: a name, and then email addresses. Two accounts belong to the
# same person if they share an address, also by way of other accounts. The same name
# alone isn't enough. Return one account per person: the name, then all their
# addresses in alphabetical order. The people can be in any order.
#
# https://leetcode.com/problems/accounts-merge
# Press Cmd+B to run the tests, which are in tests/test_accounts_merge.py.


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
