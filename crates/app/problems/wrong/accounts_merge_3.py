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
        emails = set(emails)
        hits = [p for p in people if p[1] & emails]
        if not hits:
            people.append((name, emails))
        else:
            hits[0][1].update(emails)
            if len(hits) > 1:
                hits[0][1].update(hits[1][1])
                people.remove(hits[1])
    return [[n] + sorted(es) for n, es in people]
