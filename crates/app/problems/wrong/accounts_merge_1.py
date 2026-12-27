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
    parent = list(range(len(accounts)))
    owner = {}
    for i, acc in enumerate(accounts):
        for e in acc[1:]:
            if e in owner:
                parent[owner[e]] = i
            else:
                owner[e] = i
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    groups = {}
    for i, acc in enumerate(accounts):
        groups.setdefault(find(i), set()).update(acc[1:])
    return [[accounts[i][0]] + sorted(es) for i, es in groups.items()]
