# 3Sum
#
# Find every group of three numbers from the list that add up to 0. Each position can
# be used once per group. Return each different group once. The order of the groups,
# and of the numbers in them, doesn't matter. It must be quick for long lists too.
#
# [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
#
# https://leetcode.com/problems/3sum
# Press Cmd+B to run the tests, which are in tests/test_three_sum.py.


def three_sum(numbers):
    numbers, found = sorted(numbers), []
    for i, a in enumerate(numbers):
        if i and a == numbers[i - 1]: continue
        low, high = i + 1, len(numbers) - 1
        while low < high:
            total = a + numbers[low] + numbers[high]
            if total < 0: low += 1
            elif total > 0: high -= 1
            else:
                found.append([a, numbers[low], numbers[high]]); low += 1
                while low < high and numbers[low] == numbers[low - 1]: low += 1
    return found
