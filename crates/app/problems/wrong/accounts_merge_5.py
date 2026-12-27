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
    groups = [set(a[1:]) for a in accounts]
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            if groups[i] and groups[i] & groups[j]:
                groups[i] |= groups[j]
                groups[j] = set()
    return [[a[0]] + sorted(g) for a, g in zip(accounts, groups) if g]
