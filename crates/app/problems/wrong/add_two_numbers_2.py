# Add Two Numbers
#
# Each linked list is a number with its digits backwards, so 342 is 2 -> 4 -> 3. Add
# the two numbers, and return the sum as a list of the same kind.
#
# 2 -> 4 -> 3 and 5 -> 6 -> 4 gives 7 -> 0 -> 8, because 342 + 465 = 807
#
# https://leetcode.com/problems/add-two-numbers
# Press Cmd+B to run the tests, which are in tests/test_add_two_numbers.py.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add(first, second):
    start = end = ListNode(); carry = 0
    while first and second:
        carry += first.val + second.val; first = first.next; second = second.next
        end.next = ListNode(carry % 10); end = end.next; carry //= 10
    end.next = first or second or (ListNode(carry) if carry else None)
    return start.next
