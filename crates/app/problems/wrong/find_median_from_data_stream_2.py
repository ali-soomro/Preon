# Find Median from Data Stream
#
# Numbers arrive one at a time. At any moment, find_median must return the middle one
# of all so far when they're put in order. With an even count, it's the average of the
# two in the middle. It must stay quick when there are many numbers.
#
# https://leetcode.com/problems/find-median-from-data-stream
# Press Cmd+B to run the tests.


import heapq
class MedianFinder:
    def __init__(self):
        self.low, self.high, self.mid = [], [], 0
    def add(self, number):
        if number <= self.mid:
            heapq.heappush(self.low, -number)
        else:
            heapq.heappush(self.high, number)
        if len(self.low) > len(self.high) + 1:
            heapq.heappush(self.high, -heapq.heappop(self.low))
        elif len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))
    def find_median(self):
        if len(self.low) > len(self.high):
            self.mid = -self.low[0]
        else:
            self.mid = (self.high[0] - self.low[0]) / 2
        return self.mid


# ---- Tests ----


def test_example():
    finder = MedianFinder()
    finder.add(1)
    finder.add(2)
    assert finder.find_median() == 1.5
    finder.add(3)
    assert finder.find_median() == 2


def test_not_in_order():
    finder = MedianFinder()
    found = []
    for n in [5, 15, 1, 3]:
        finder.add(n)
        found.append(finder.find_median())
    assert found == [5, 10, 5, 4]


def test_equal_numbers():
    finder = MedianFinder()
    for n in [2, 2, 2, 2]:
        finder.add(n)
    assert finder.find_median() == 2


def test_negative_numbers():
    finder = MedianFinder()
    for n in [-1, -2, -3]:
        finder.add(n)
    assert finder.find_median() == -2


def test_quick():
    finder = MedianFinder()
    for n in range(50_000):
        finder.add(n * 7919 % 50_000)
        finder.find_median()
    assert finder.find_median() == 24_999.5


def test_without_asking_in_between():
    finder = MedianFinder()
    for n in [5, 3, 0]:
        finder.add(n)
    assert finder.find_median() == 3
