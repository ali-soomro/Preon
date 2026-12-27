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
    groups = []
    for name, *emails in accounts:
        emails = set(emails); rest = []
        for n, e in groups:
            if e & emails: emails |= e
            else: rest.append((n, e))
        groups = rest + [(name, emails)]
    return [[n] + sorted(e) for n, e in groups]
