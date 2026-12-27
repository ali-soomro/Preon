# Find Median from Data Stream
#
# Numbers arrive one at a time. At any moment, find_median must return the middle one
# of all so far when they're put in order. With an even count, it's the average of the
# two in the middle. It must stay quick when there are many numbers.
#
# https://leetcode.com/problems/find-median-from-data-stream
# Press Cmd+B to run the tests, which are in tests/test_find_median_from_data_stream.py.


from heapq import heappush, heappop

class MedianFinder:
    def __init__(self): self.low, self.high = [], []
    def add(self, n):
        heappush(self.low, -n); heappush(self.high, -heappop(self.low))
        if len(self.high) > len(self.low): heappush(self.low, -heappop(self.high))
    def find_median(self):
        return -self.low[0] if len(self.low) > len(self.high) else (self.high[0] - self.low[0]) / 2
