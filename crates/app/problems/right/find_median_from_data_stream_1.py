# Find Median from Data Stream
#
# Numbers arrive one at a time. At any moment, find_median must return the middle one
# of all so far when they're put in order. With an even count, it's the average of the
# two in the middle. It must stay quick when there are many numbers.
#
# https://leetcode.com/problems/find-median-from-data-stream
# Press Cmd+B to run the tests, which are in tests/test_find_median_from_data_stream.py.


import heapq
class MedianFinder:
    def __init__(self):
        self.low, self.high = [], []
    def add(self, number):
        heapq.heappush(self.low, -number)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))
    def find_median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (self.high[0] - self.low[0]) / 2
