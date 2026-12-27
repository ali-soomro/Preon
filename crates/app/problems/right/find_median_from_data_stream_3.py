# Find Median from Data Stream
#
# Numbers arrive one at a time. At any moment, find_median must return the middle one
# of all so far when they're put in order. With an even count, it's the average of the
# two in the middle. It must stay quick when there are many numbers.
#
# https://leetcode.com/problems/find-median-from-data-stream
# Press Cmd+B to run the tests, which are in tests/test_find_median_from_data_stream.py.


import bisect
class MedianFinder:
    def __init__(self):
        self.all = []
    def add(self, number):
        bisect.insort(self.all, number)
    def find_median(self):
        n = len(self.all)
        if n % 2:
            return self.all[n // 2]
        return (self.all[n // 2 - 1] + self.all[n // 2]) / 2
