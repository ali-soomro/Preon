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
    for name, *emails in accounts:
        for e in emails:
            names[e] = name
            near.setdefault(e, set()).add(emails[0])
            near.setdefault(emails[0], set()).add(e)
    seen, out = set(), []
    def go(e, group):
        seen.add(e)
        group.append(e)
        for o in near[e]:
            if o not in seen:
                go(o, group)
    for e in near:
        if e not in seen:
            group = []
            go(e, group)
            out.append([names[e]] + sorted(group))
    return out
