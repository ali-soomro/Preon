# Find Median from Data Stream
#
# Numbers arrive one at a time. At any moment, find_median must return the middle one
# of all so far when they're put in order. With an even count, it's the average of the
# two in the middle. It must stay quick when there are many numbers.
#
# https://leetcode.com/problems/find-median-from-data-stream
# Press Cmd+B to run the tests, which are in tests/test_find_median_from_data_stream.py.


class MedianFinder:
    def __init__(self): self.items = []
    def add(self, n): self.items.append(n)
    def find_median(self):
        items = sorted(self.items, key=lambda n: n); m = len(items) // 2
        return items[m] if len(items) % 2 else (items[m - 1] + items[m]) / 2
