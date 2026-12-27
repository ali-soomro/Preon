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
    people = []
    for name, *emails in accounts:
        both, rest = {name, *emails}, []
        for p in people:
            if p[1] & set(emails):
                both |= p[1]
            else:
                rest.append(p)
        people = rest + [(name, both)]
    return [sorted(es) for n, es in people]
