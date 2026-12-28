# Top Interview 150: backtracking, divide and conquer, binary search, heaps, bits, maths and dynamic programming.
from build import P

COUNTED = '''
class Counted(list):
    # A list that counts how often you look at its numbers. Comparing them inside of it counts
    # too, which is how sort, index and heapify do it.
    def __init__(self, numbers):
        class Number(int):
            def __lt__(number, other):
                self.looks += 1
                return int.__lt__(number, other)

            def __eq__(number, other):
                self.looks += 1
                return int.__eq__(number, other)

            __hash__ = int.__hash__

        self.looks = 0
        list.__init__(self, map(Number, numbers))

    def __getitem__(self, i):
        found = list.__getitem__(self, i)
        self.looks += len(found) if isinstance(i, slice) else 1
        return list(map(self.bare, found)) if isinstance(i, slice) else self.bare(found)

    def bare(self, item):
        # You can put anything else in, such as infinity.
        return int(item) if isinstance(item, int) else item

    def __iter__(self):
        return (self[i] for i in range(len(self)))

    def __reversed__(self):
        return iter(self[::-1])

    def __add__(self, other):
        return self[:] + list(other)

    def __radd__(self, other):
        return list(other) + self[:]

    def __mul__(self, times):
        return self[:] * times

    __rmul__ = __mul__

    def copy(self):
        return self[:]

    def after(self, i):
        # What comes after it has to move.
        return len(range(len(self))[i:]) if i >= 0 else min(-i, len(self))

    def pop(self, i=-1):
        self.looks += self.after(i)
        return self.bare(list.pop(self, i))

    def __delitem__(self, i):
        # Cutting off the end moves nothing.
        start, stop, step = i.indices(len(self)) if isinstance(i, slice) else (0, 0, 0)
        self.looks += self.after(i) if not step else len(self) - max(start, stop) if step == 1 else len(self)
        list.__delitem__(self, i)

    def __setitem__(self, i, items):
        if isinstance(i, slice):
            items = list(items)
            start, stop, step = i.indices(len(self))
            self.looks += len(items) + (len(self) - max(start, stop) if len(items) != len(range(start, stop, step)) else 0)
        list.__setitem__(self, i, items)

    def remove(self, item):
        del self[self.index(item)]

    def append(self, item):
        self.looks += 1
        list.append(self, item)

    def extend(self, items):
        items = list(items)
        self.looks += len(items)
        list.extend(self, items)

    def __iadd__(self, items):
        self.extend(items)
        return self

    def __imul__(self, times):
        self[:] = self * times
        return self

    def insert(self, i, item):
        self.looks += 1 + self.after(i)
        list.insert(self, i, item)

    def reverse(self):
        self.looks += len(self)
        list.reverse(self)

    def sort(self, **how):
        self.looks += len(self)
        list.sort(self, **how)
'''

P("combinations", "combinations(n, k)", """
Return every way to choose k different numbers from 1 to n. The order doesn't matter: [1, 2] and [2, 1] are the same choice, so return only one of them.
4 and 2 -> [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]
""", """
example: groups(combinations(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
only_one: groups(combinations(1, 1)) == [[1]]
all_of_them: groups(combinations(3, 3)) == [[1, 2, 3]]
one_at_a_time: groups(combinations(3, 1)) == [[1], [2], [3]]
ten_and_five:
  found = groups(combinations(10, 5))
  assert len(found) == 252
  assert len({tuple(group) for group in found}) == 252, "some choices are there twice"
""", """
if k == 0: return [[]]
return [rest + [last] for last in range(k, n + 1) for rest in combinations(last - 1, k - 1)]
""", helpers="""
def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)
""", wrong=["if k == 0: return [[]]\nreturn [rest + [last] for last in range(1, n + 1) for rest in combinations(n, k - 1) if last not in rest]", "if k == 0: return [[]]\nreturn [rest + [last] for last in range(k, n) for rest in combinations(last - 1, k - 1)]"])

P("n-queens-ii", "count_queens(n)", """
A queen on a chessboard attacks everything in her row, her column and both diagonals. In how many ways can you put n queens on an n by n board so that no two attack each other?
4 -> 2
""", """
example: count_queens(4) == 2
one: count_queens(1) == 1
no_way: count_queens(3) == 0
five: count_queens(5) == 10
six: count_queens(6) == 4
normal_board: count_queens(8) == 92
""", """
def place(row, columns, down, up):
    if row == n: return 1
    return sum(place(row + 1, columns | {c}, down | {row - c}, up | {row + c}) for c in range(n) if c not in columns and row - c not in down and row + c not in up)
return place(0, frozenset(), frozenset(), frozenset())
""", wrong=["def place(row, columns, down):\n    if row == n: return 1\n    return sum(place(row + 1, columns | {c}, down | {row - c}) for c in range(n) if c not in columns and row - c not in down)\nreturn place(0, frozenset(), frozenset())"])

P("generate-parentheses", "brackets(n)", """
Return every text with n opening and n closing round brackets in which each one is closed properly. Any order is fine, but each text only once.
2 -> "(())" and "()()"
""", """
example: sorted(brackets(3)) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
one: sorted(brackets(1)) == ["()"]
two: sorted(brackets(2)) == ["(())", "()()"]
four:
  found = brackets(4)
  assert len(found) == 14
  assert "(())(())" in found
eight:
  found = brackets(8)
  assert len(found) == len(set(found)) == 1430
""", """
found = []
def grow(text, opened, closed):
    if closed == n: found.append(text)
    if opened < n: grow(text + "(", opened + 1, closed)
    if closed < opened: grow(text + ")", opened, closed + 1)
grow("", 0, 0)
return found
""", wrong=["if n == 1: return ['()']\nreturn list({t for old in brackets(n - 1) for t in ('(' + old + ')', '()' + old, old + '()')})"])

P("convert-sorted-array-to-binary-search-tree", "build_tree(numbers)", """
The numbers are in order and all different. Build a binary search tree from them: everything on a node's left is smaller, and everything on its right is bigger. For every node, the heights of its two sides must differ by one at most. Return the root. If several trees are possible, any of them is fine.
""", """
example: check([-10, -3, 0, 5, 9])
two_numbers: check([1, 3])
one_number: check([1])
seven_numbers: check([1, 2, 3, 4, 5, 6, 7])
a_thousand_numbers: check(list(range(1000)))
""", """
if not numbers: return None
i = len(numbers) // 2
root = TreeNode(numbers[i])
root.left, root.right = build_tree(numbers[:i]), build_tree(numbers[i + 1:])
return root
""", uses="tree", helpers="""
def check(numbers):
    found = []

    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        found.append(node.val)
        right = height(node.right)
        assert abs(left - right) <= 1, f"the two sides of {node.val} are {left} and {right} high"
        return max(left, right) + 1

    height(build_tree(list(numbers)))
    assert found == numbers, "going through the tree from left to right doesn't give the numbers"
""", wrong=["root = None\nfor n in reversed(numbers): root = TreeNode(n, None, root)\nreturn root", "if not numbers: return None\nnodes = [TreeNode(n) for n in numbers]\nfor i, node in enumerate(nodes):\n    if 2 * i + 1 < len(nodes): node.left = nodes[2 * i + 1]\n    if 2 * i + 2 < len(nodes): node.right = nodes[2 * i + 2]\nreturn nodes[0]"])

P("sort-list", "sort_list(head)", """
Put the linked list in order, from the smallest to the biggest, and return its first node. It must be quick for long lists too, so moving one node at a time to its place isn't enough. Lists can have 40,000 nodes, so join sorted parts with a loop: recursion would go too deep.
4 -> 2 -> 1 -> 3 gives 1 -> 2 -> 3 -> 4
""", """
example: values(sort_list(linked(4, 2, 1, 3))) == [1, 2, 3, 4]
negative_numbers: values(sort_list(linked(-1, 5, 3, 4, 0))) == [-1, 0, 3, 4, 5]
equal_numbers: values(sort_list(linked(2, 1, 2, 1))) == [1, 1, 2, 2]
one_node: values(sort_list(linked(1))) == [1]
already_in_order: values(sort_list(linked(1, 2, 3))) == [1, 2, 3]
long_list:
  for step in (7_919, 7_927, 7_933):
      numbers = [i * step % 39_989 for i in range(39_989)]
      assert values(sort_list(linked(*numbers))) == list(range(39_989))
""", """
if not head or not head.next: return head
slow, fast = head, head.next
while fast and fast.next: slow, fast = slow.next, fast.next.next
second = slow.next; slow.next = None
a, b = sort_list(head), sort_list(second)
start = end = ListNode()
while a and b:
    if a.val <= b.val: end.next = a; a = a.next
    else: end.next = b; b = b.next
    end = end.next
end.next = a or b
return start.next
""", slow="""
start = ListNode()
while head:
    node, head = head, head.next
    before = start
    while before.next and before.next.val < node.val: before = before.next
    node.next = before.next; before.next = node
return start.next
""", uses="list", wrong=["found = set()\nwhile head: found.add(head.val); head = head.next\nfor value in sorted(found, reverse=True): head = ListNode(value, head)\nreturn head"])

P("construct-quad-tree", "build(grid)", """
The grid is square, holds only 0 and 1, and its size is 1, 2, 4, 8 and so on. Describe it as a tree. If all cells are the same, it's a single leaf: is_leaf is True and val is the number in the cells. Otherwise split the grid into quarters: is_leaf is False, val can be anything, and the four quarters are described in the same way. Return the root.
""", """
example: shape(build([[0, 1], [1, 0]])) == [0, 1, 1, 0]
all_the_same: shape(build([[1, 1], [1, 1]])) == 1
one_cell: shape(build([[0]])) == 0
one_quarter_is_mixed: shape(build([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])) == [1, 0, 0, [1, 0, 0, 1]]
eight_by_eight: shape(build([[1, 1, 1, 1, 0, 0, 0, 0]] * 2 + [[1] * 8] * 2 + [[1, 1, 1, 1, 0, 0, 0, 0]] * 4)) == [1, [0, 0, 1, 1], 1, 0]
only_one_corner_is_mixed: shape(build([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 1]])) == [1, 1, 1, [1, 0, 0, 1]]
""", """
size = len(grid); half = size // 2
if all(n == grid[0][0] for row in grid for n in row): return Node(grid[0][0], True)
part = lambda r, c: build([row[c:c + half] for row in grid[r:r + half]])
return Node(1, False, part(0, 0), part(0, half), part(half, 0), part(half, half))
""", before="""
class Node:
    def __init__(self, val, is_leaf, top_left=None, top_right=None, bottom_left=None, bottom_right=None):
        self.val = val
        self.is_leaf = is_leaf
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right
""", helpers="""
def shape(node):
    # A leaf is just its number, and anything else is a list of its four quarters.
    if node.is_leaf:
        return int(node.val)
    return [shape(part) for part in (node.top_left, node.top_right, node.bottom_left, node.bottom_right)]
""", wrong=["size = len(grid); half = size // 2\nif size == 1: return Node(grid[0][0], True)\npart = lambda r, c: build([row[c:c + half] for row in grid[r:r + half]])\nreturn Node(1, False, part(0, 0), part(0, half), part(half, 0), part(half, half))",
            "size = len(grid); half = size // 2\nif all(n == grid[0][0] for row in grid for n in row): return Node(grid[0][0], True)\npart = lambda r, c: build([row[c:c + half] for row in grid[r:r + half]])\nreturn Node(1, False, part(0, 0), part(half, 0), part(0, half), part(half, half))"])

P("maximum-sum-circular-subarray", "best_circle(numbers)", """
The numbers stand in a circle, so the first comes after the last. Choose a run of neighbouring numbers with the biggest sum, and return that sum. The run has at least one number, and uses none of them twice. The list can be very long, so going through it again for every number is too slow.
[5, -3, 5] -> 10, for the last and the first number
""", """
example: best_circle([5, -3, 5]) == 10
no_need_to_go_round: best_circle([1, -2, 3, -2]) == 3
all_negative: best_circle([-3, -2, -3]) == -2
three_numbers_round_the_end: best_circle([3, -1, 2, -1]) == 4
all_of_them: best_circle([1, 2, 3]) == 6
one_number: best_circle([-5]) == -5
in_the_middle: best_circle([-9, 4, 4, -9]) == 8
long_circle: best_circle([1, -1] * 15_000) == 1
across_the_smallest: best_circle([10, -5, 10, -4, -4]) == 15
""", """
high = low = 0; best, worst = numbers[0], numbers[0]
for n in numbers:
    high = max(high, 0) + n; best = max(best, high)
    low = min(low, 0) + n; worst = min(worst, low)
return max(best, sum(numbers) - worst) if best > 0 else best
""", slow="""
best = numbers[0]
for i in range(len(numbers)):
    total = 0
    for j in range(len(numbers)):
        total += numbers[(i + j) % len(numbers)]
        if total > best: best = total
return best
""", wrong=["high = low = 0; best, worst = numbers[0], numbers[0]\nfor n in numbers:\n    high = max(high, 0) + n; best = max(best, high)\n    low = min(low, 0) + n; worst = min(worst, low)\nreturn max(best, sum(numbers) - worst)",
            "high = 0; best = numbers[0]\nfor n in numbers: high = max(high, 0) + n; best = max(best, high)\nreturn best", "high = 0; best = numbers[0]\nfor n in numbers * 2: high = max(high, 0) + n; best = max(best, high)\nreturn best"])

P("search-insert-position", "insert_position(numbers, target)", """
The numbers are in order and all different. Return the target's position, or the position where it would have to go to keep them in order. Halve what's left to search each time, instead of looking at every number. Taking a slice counts as looking at everything in it.
[1, 3, 5, 6] and 2 -> 1
""", """
example: insert_position([1, 3, 5, 6], 5) == 2
in_between: insert_position([1, 3, 5, 6], 2) == 1
at_the_end: insert_position([1, 3, 5, 6], 7) == 4
at_the_start: insert_position([1, 3, 5, 6], 0) == 0
one_number: insert_position([4], 4) == 0
the_last: insert_position([1, 3], 3) == 1
few_looks:
  numbers = Counted(range(0, 200_000, 2))
  assert insert_position(numbers, 150_001) == 75_001
  assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
""", """
low, high = 0, len(numbers)
while low < high:
    middle = (low + high) // 2
    if numbers[middle] < target: low = middle + 1
    else: high = middle
return low
""", slow="""
for i in range(len(numbers)):
    if numbers[i] >= target: return i
return len(numbers)
""", helpers=COUNTED, wrong=["from bisect import bisect_left\nextra = (1 << len(numbers).bit_length()) - len(numbers)\nnumbers.extend([float('inf')] * extra)\nfound = bisect_left(numbers, target)\ndel numbers[-extra:]\nreturn found",
            "offset = 0\nwhile numbers:\n    middle = len(numbers) // 2\n    if numbers[middle] < target: offset += middle + 1; numbers[:middle + 1] = []\n    else: numbers[middle:] = []\nreturn offset",
            "low, high = 0, len(numbers) - 1\nwhile low < high:\n    middle = (low + high) // 2\n    if numbers[middle] < target: low = middle + 1\n    else: high = middle\nreturn low"])

P("search-a-2d-matrix", "contains(grid, target)", """
Every row of the grid is in order, and each row starts with a bigger number than the one before ends with. Return True if the target is in the grid. Don't look at every number. Taking a slice counts as looking at everything in it.
""", """
example: contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) == True
not_there: contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) == False
between_two_rows: contains([[1, 3], [10, 11]], 8) == False
the_first: contains([[1, 3], [10, 11]], 1) == True
the_last: contains([[1, 3], [10, 11]], 11) == True
too_big: contains([[1, 3], [10, 11]], 12) == False
one_number: contains([[1]], 1) == True
few_looks:
  for target, there in [(249_998, True), (1, True), (-1, False)]:
      rows = [Counted(range(row * 500, row * 500 + 500)) for row in range(500)]
      assert contains(list(rows), target) == there
      looks = sum(row.looks for row in rows)
      assert looks <= 20_000, f"you looked at {looks} numbers"
last_of_a_wide_grid: contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60) == True
""", """
width = len(grid[0]); low, high = 0, len(grid) * width - 1
while low <= high:
    middle = (low + high) // 2; n = grid[middle // width][middle % width]
    if n == target: return True
    if n < target: low = middle + 1
    else: high = middle - 1
return False
""", slow="""
for row in grid:
    for n in row:
        if n == target: return True
return False
""", helpers=COUNTED, wrong=['while grid:\n    if target in grid.pop(): return True\nreturn False',
            'while grid:\n    row = grid.pop(0)\n    if target in row: return True\nreturn False',
            "width = len(grid[0]); low, high = 0, len(grid) * width - 1\nwhile low < high:\n    middle = (low + high) // 2; n = grid[middle // width][middle % width]\n    if n == target: return True\n    if n < target: low = middle + 1\n    else: high = middle - 1\nreturn False"])

P("find-peak-element", "find_peak(numbers)", """
A peak is a number that's bigger than those next to it. The first and last number only need to be bigger than their one neighbour. Neighbours are never equal. Return the position of a peak. If there are several, any one is fine. Don't look at every number. Taking a slice counts as looking at everything in it.
[1, 2, 3, 1] -> 2
""", """
example: check([1, 2, 3, 1])
two_peaks: check([1, 2, 1, 3, 5, 6, 4])
one_number: check([1])
rising: check([1, 2, 3])
falling: check([3, 2, 1])
two_numbers: check([1, 2])
up_and_down: check([5, 1, 5, 1, 5, 1])
few_looks:
  numbers = Counted(list(range(70_000)) + list(range(30_000)))
  assert find_peak(numbers) in (69_999, 99_999)
  assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
""", """
low, high = 0, len(numbers) - 1
while low < high:
    middle = (low + high) // 2
    if numbers[middle] < numbers[middle + 1]: low = middle + 1
    else: high = middle
return low
""", slow="""
return max(range(len(numbers)), key=lambda i: numbers[i])
""", helpers="""
def check(numbers):
    i = find_peak(list(numbers))
    assert isinstance(i, int) and 0 <= i < len(numbers), f"{i} isn't a position in the list"
    near = numbers[max(0, i - 1):i] + numbers[i + 1:i + 2]
    assert all(numbers[i] > other for other in near), f"the {numbers[i]} at position {i} isn't a peak"


""" + COUNTED.strip("\n"), wrong=["return next((i for i in range(1, len(numbers) - 1) if numbers[i - 1] < numbers[i] > numbers[i + 1]), 0)"])

P("find-first-and-last-position-of-element-in-sorted-array", "positions(numbers, target)", """
The numbers are in order. Return the first and the last position of the target, or [-1, -1] if it isn't there. Halve what's left to search each time, instead of looking at every number. Taking a slice counts as looking at everything in it.
[5, 7, 7, 8, 8, 10] and 8 -> [3, 4]
""", """
example: positions([5, 7, 7, 8, 8, 10], 8) == [3, 4]
not_there: positions([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
empty_list: positions([], 0) == [-1, -1]
only_once: positions([1, 2, 3], 2) == [1, 1]
all_equal: positions([2, 2, 2], 2) == [0, 2]
at_the_end: positions([1, 4, 4], 4) == [1, 2]
too_big: positions([1, 2], 9) == [-1, -1]
few_looks:
  numbers = Counted([1] + [7] * 99_998 + [9])
  first, last = positions(numbers, 7)
  assert (first, last) == (1, 99_998)
  assert numbers.looks <= 200, f"you looked at the list {numbers.looks} times"
few_looks_near_the_end:
  numbers = Counted(range(100_000))
  first, last = positions(numbers, 99_998)
  assert (first, last) == (99_998, 99_998)
  first, last = positions(numbers, 200_000)
  assert (first, last) == (-1, -1)
  assert numbers.looks <= 400, f"you looked at the list {numbers.looks} times"
""", """
def first(value):
    low, high = 0, len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < value: low = middle + 1
        else: high = middle
    return low
a, b = first(target), first(target + 1)
return [a, b - 1] if a < b else [-1, -1]
""", slow="""
found = [i for i in range(len(numbers)) if numbers[i] == target]
return [found[0], found[-1]] if found else [-1, -1]
""", helpers=COUNTED, wrong=["from bisect import bisect_left, bisect_right\nn = len(numbers)\nnumbers.extend(numbers)\na, b = bisect_left(numbers, target, 0, n), bisect_right(numbers, target, n, 2 * n) - n\nreturn [a, b - 1] if a < b else [-1, -1]",
            "from bisect import bisect_left, bisect_right\nn = len(numbers)\nnumbers += numbers\na, b = bisect_left(numbers, target, 0, n), bisect_right(numbers, target, n, 2 * n) - n\nreturn [a, b - 1] if a < b else [-1, -1]",
            "from bisect import bisect_right\ntry: first = numbers.index(target)\nexcept ValueError: return [-1, -1]\nreturn [first, bisect_right(numbers, target) - 1]",
            "def first(value):\n    low, high = 0, len(numbers)\n    while low < high:\n        middle = (low + high) // 2\n        if numbers[middle] < value: low = middle + 1\n        else: high = middle\n    return low\nreturn [first(target), first(target + 1) - 1]"])

P("find-minimum-in-rotated-sorted-array", "smallest(numbers)", """
A list of different numbers was in order, and then some of them were moved from the start to the end, or none. Return the smallest number. Halve what's left to search each time, instead of looking at every number. Taking a slice counts as looking at everything in it.
[3, 4, 5, 1, 2] -> 1
""", """
example: smallest([3, 4, 5, 1, 2]) == 1
moved_further: smallest([4, 5, 6, 7, 0, 1, 2]) == 0
nothing_moved: smallest([11, 13, 15, 17]) == 11
one_number: smallest([1]) == 1
two_numbers: smallest([2, 1]) == 1
smallest_comes_last: smallest([2, 3, 4, 5, -1]) == -1
smallest_comes_second: smallest([9, 1, 2, 3, 4]) == 1
few_looks:
  numbers = Counted(list(range(60_000, 100_000)) + list(range(60_000)))
  assert smallest(numbers) == 0
  assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
""", """
low, high = 0, len(numbers) - 1
while low < high:
    middle = (low + high) // 2
    if numbers[middle] > numbers[high]: low = middle + 1
    else: high = middle
return numbers[low]
""", slow="""
return min(numbers)
""", helpers=COUNTED, wrong=["first = numbers[0]\nnumbers.remove(first)\nif not numbers: return first\nlow, high = 0, len(numbers) - 1\nwhile low < high:\n    middle = (low + high) // 2\n    if numbers[middle] > numbers[high]: low = middle + 1\n    else: high = middle\nreturn min(first, numbers[low])",
            "first = numbers.pop(0)\nif not numbers: return first\nlow, high = 0, len(numbers) - 1\nwhile low < high:\n    middle = (low + high) // 2\n    if numbers[middle] > numbers[high]: low = middle + 1\n    else: high = middle\nreturn min(first, numbers[low])",
            "low, high = 0, len(numbers) - 1\nwhile low < high:\n    middle = (low + high) // 2\n    if numbers[middle] >= numbers[low]: low = middle + 1\n    else: high = middle\nreturn numbers[low]",
            "numbers.sort()\nreturn numbers[0]", "numbers.sort(key=lambda n: -n)\nreturn numbers[-1]", "from heapq import heapify\nheapify(numbers)\nreturn numbers[0]",
            "return min([numbers.pop() for _ in range(len(numbers))])", "return min(numbers * 1)"])

P("median-of-two-sorted-arrays", "median(first, second)", """
Both lists are in order, and one of them can be empty. Return the median of all the numbers together: the one in the middle, or the average of the two in the middle. Don't look at every number. Taking a slice counts as looking at everything in it.
[1, 3] and [2] -> 2, and [1, 2] and [3, 4] -> 2.5
""", """
example: median([1, 3], [2]) == 2
between_two: median([1, 2], [3, 4]) == 2.5
one_is_empty: median([], [1]) == 1
the_other_is_empty: median([2, 3], []) == 2.5
all_equal: median([0, 0], [0, 0]) == 0
very_different_lengths: median([1], [2, 3, 4, 5, 6]) == 3.5
far_apart: median([100, 200], [1, 2, 3]) == 3
negative_numbers: median([-5, -1], [-3]) == -3
few_looks:
  first, second = Counted(range(0, 100_000, 2)), Counted(range(1, 100_000, 2))
  assert median(first, second) == 49_999.5
  looks = first.looks + second.looks
  assert looks <= 2_000, f"you looked at the lists {looks} times"
first_is_much_longer: median([1, 2, 3, 4, 5, 6], [100]) == 4
""", """
if len(first) > len(second): first, second = second, first
count = len(first) + len(second); half = (count + 1) // 2; low, high = 0, len(first)
while True:
    i = (low + high) // 2; j = half - i
    a = first[i - 1] if i else float("-inf"); b = first[i] if i < len(first) else float("inf")
    c = second[j - 1] if j else float("-inf"); d = second[j] if j < len(second) else float("inf")
    if a > d: high = i - 1
    elif c > b: low = i + 1
    else: return max(a, c) if count % 2 else (max(a, c) + min(b, d)) / 2
""", slow="""
both = sorted(list(iter(first)) + list(iter(second))); half = len(both) // 2
return both[half] if len(both) % 2 else (both[half - 1] + both[half]) / 2
""", helpers=COUNTED, wrong=["def one(x): return (x[(len(x) - 1) // 2] + x[len(x) // 2]) / 2 if x else 0\nreturn (one(first) + one(second)) / (2 if first and second else 1)", "both = sorted(first + second)\nreturn both[len(both) // 2]"])

P("kth-largest-element-in-an-array", "kth_largest(numbers, k)", """
Return the k-th biggest number, where 1 means the biggest. Equal numbers each count. Try it without putting the whole list in order.
[3, 2, 1, 5, 6, 4] and 2 -> 5
""", """
example: kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
equal_numbers_count: kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
one_number: kth_largest([1], 1) == 1
the_smallest: kth_largest([7, 3, 9], 3) == 3
negative_numbers: kth_largest([-1, -5, -3], 2) == -3
all_equal: kth_largest([2, 2, 2], 2) == 2
many_numbers: kth_largest([i * 7_919 % 100_003 for i in range(100_003)], 1_000) == 99_003
""", """
import heapq
return heapq.nlargest(k, numbers)[-1]
""", wrong=["return sorted(set(numbers), reverse=True)[min(k, len(set(numbers))) - 1]", "return sorted(numbers)[k - 1]"])

P("ipo", "best_capital(k, capital, profits, needs)", """
You can do at most k projects, one after another. Project i needs a capital of needs[i] before you can start it, and adds profits[i] to your capital. Doing it doesn't use up the capital it needs. Each project can be done once. Return the biggest capital you can end up with. There can be very many projects, so looking through all of them each time is too slow.
k = 2, capital 0, profits [1, 2, 3] and needs [0, 1, 1] -> 4
""", """
example: best_capital(2, 0, [1, 2, 3], [0, 1, 1]) == 4
one_leads_to_the_next: best_capital(3, 0, [1, 2, 3], [0, 1, 2]) == 6
cant_start: best_capital(2, 0, [5], [1]) == 0
fewer_projects_than_k: best_capital(10, 1, [1], [0]) == 2
the_best_of_those_you_can_do: best_capital(1, 0, [1, 5, 9], [0, 0, 3]) == 5
none_allowed: best_capital(0, 7, [1], [0]) == 7
an_old_one_later: best_capital(3, 0, [2, 3, 1], [0, 0, 4]) == 6
many_projects: best_capital(40_000, 0, [1] * 40_000, list(range(40_000))) == 40_000
""", """
import heapq
waiting, ready, i = sorted(zip(needs, profits)), [], 0
for _ in range(k):
    while i < len(waiting) and waiting[i][0] <= capital: heapq.heappush(ready, -waiting[i][1]); i += 1
    if not ready: break
    capital -= heapq.heappop(ready)
return capital
""", slow="""
left = list(zip(needs, profits))
for _ in range(k):
    best = -1
    for i in range(len(left)):
        if left[i][0] <= capital and (best < 0 or left[i][1] > left[best][1]): best = i
    if best < 0: break
    capital += left.pop(best)[1]
return capital
""", wrong=["for need, profit in sorted(zip(needs, profits))[:k]:\n    if need <= capital: capital += profit\nreturn capital", "for profit, need in sorted(zip(profits, needs), reverse=True):\n    if need <= capital and k: capital += profit; k -= 1\nreturn capital"])

P("find-k-pairs-with-smallest-sums", "smallest_pairs(first, second, k)", """
Both lists are in order. A pair is one number from the first list and one from the second. Return the k pairs with the smallest sums, or all of them if there are fewer than k. Any order is fine, and so is any choice between equal sums.
[1, 7, 11] and [2, 4, 6] with k = 3 -> [1, 2], [1, 4], [1, 6]
""", """
example: check([1, 7, 11], [2, 4, 6], 3, [3, 5, 7])
equal_numbers: check([1, 1, 2], [1, 2, 3], 2, [2, 2])
fewer_than_k: check([1, 2], [3], 3, [4, 5])
only_one: check([5], [6], 1, [11])
negative_numbers: check([-5, 0], [1, 2], 3, [-4, -3, 1])
from_both_lists: check([1, 2, 3], [1, 2, 3], 6, [2, 3, 3, 4, 4, 4])
long_lists: check(list(range(1_500)), list(range(1_500)), 6, [0, 1, 1, 2, 2, 2])
all_equal: check([1, 1], [1, 1], 4, [2, 2, 2, 2])
""", """
import heapq
heap, answer = [(a + second[0], i, 0) for i, a in enumerate(first)], []
while heap and len(answer) < k:
    _, i, j = heapq.heappop(heap); answer.append([first[i], second[j]])
    if j + 1 < len(second): heapq.heappush(heap, (first[i] + second[j + 1], i, j + 1))
return answer
""", helpers="""
def check(first, second, k, sums):
    pairs = [tuple(pair) for pair in smallest_pairs(list(first), list(second), k)]
    for a, b in pairs:
        assert pairs.count((a, b)) <= first.count(a) * second.count(b), f"{a} and {b} can't be paired that often"
    assert sorted(a + b for a, b in pairs) == sums
""", wrong=["return [[a, b] for a in first for b in second][:k]", "i = j = 0; answer = []\nwhile len(answer) < k:\n    answer.append([first[i], second[j]])\n    if i + 1 == len(first) and j + 1 == len(second): break\n    if j + 1 == len(second) or i + 1 < len(first) and first[i + 1] + second[j] < first[i] + second[j + 1]: i += 1\n    else: j += 1\nreturn answer"])

P("reverse-bits", "reverse_bits(number)", """
Write the number with exactly 32 binary digits, turn those digits around, and return the number you get.
1 -> 2147483648, because the last digit becomes the first
""", """
example: reverse_bits(43261596) == 964176192
nearly_all_ones: reverse_bits(4294967293) == 3221225471
zero: reverse_bits(0) == 0
one: reverse_bits(1) == 2 ** 31
only_the_first: reverse_bits(2 ** 31) == 1
all_ones: reverse_bits(2 ** 32 - 1) == 2 ** 32 - 1
""", """
answer = 0
for _ in range(32): answer = answer * 2 + number % 2; number //= 2
return answer
""", wrong=["return int(bin(number)[2:][::-1], 2)"])

P("number-of-1-bits", "count_ones(number)", """
Return how many ones the number has when it's written in binary.
11 -> 3, because it's 1011
""", """
example: count_ones(11) == 3
only_one: count_ones(128) == 1
many: count_ones(2147483645) == 30
zero: count_ones(0) == 0
all_ones: count_ones(2 ** 40 - 1) == 40
two: count_ones(2) == 1
""", """
count = 0
while number: number &= number - 1; count += 1
return count
""", wrong=["return number.bit_length()", "return str(number).count('1')"])

P("single-number", "find_single(numbers)", """
Every number is in the list exactly twice, except for one that's there once. Return that one. Can you do it without storing the numbers you've seen? The list can be very long, so counting each number separately is too slow.
[4, 1, 2, 1, 2] -> 4
""", """
example: find_single([4, 1, 2, 1, 2]) == 4
at_the_end: find_single([2, 2, 1]) == 1
one_number: find_single([1]) == 1
negative_number: find_single([5, -1, 5]) == -1
zero: find_single([7, 0, 7]) == 0
long_list: find_single(list(range(30_000)) + [99_999] + list(range(30_000))) == 99_999
""", """
answer = 0
for n in numbers: answer ^= n
return answer
""", slow="""
for n in sorted(numbers):
    if numbers.count(n) == 1: return n
""", wrong=["return next((a for a, b in zip(numbers, numbers[1:]) if a != b), numbers[0])"])

P("single-number-ii", "find_single(numbers)", """
Every number is in the list exactly three times, except for one that's there once. Return that one. Can you do it with only a few extra variables? The list can be very long, so counting each number separately is too slow.
[2, 2, 3, 2] -> 3
""", """
example: find_single([2, 2, 3, 2]) == 3
at_the_end: find_single([0, 1, 0, 1, 0, 1, 99]) == 99
negative_numbers: find_single([-2, -2, 1, -2]) == 1
negative_answer: find_single([5, 5, -7, 5]) == -7
one_number: find_single([4]) == 4
zero: find_single([3, 0, 3, 3]) == 0
long_list: find_single(list(range(1, 20_001)) * 3 + [77_777]) == 77_777
""", """
ones = twos = 0
for n in numbers: ones = (ones ^ n) & ~twos; twos = (twos ^ n) & ~ones
return ones
""", slow="""
for n in sorted(numbers):
    if numbers.count(n) == 1: return n
""", wrong=["answer = 0\nfor n in numbers: answer ^= n\nreturn answer", "answer = 0\nfor bit in range(32):\n    if sum(n >> bit & 1 for n in numbers) % 3: answer |= 1 << bit\nreturn answer"])

P("bitwise-and-of-numbers-range", "and_range(left, right)", """
Combine all the numbers from left to right, both included, with & (bitwise and): a binary digit of the answer is only 1 if it's 1 in every one of them. Return the result. There can be billions of numbers.
5 and 7 -> 4, because 101 & 110 & 111 is 100
""", """
example: and_range(5, 7) == 4
zero: and_range(0, 0) == 0
one_number: and_range(6, 6) == 6
nothing_in_common: and_range(1, 2_147_483_647) == 0
two_numbers: and_range(12, 13) == 12
longer_start: and_range(26, 30) == 24
billions: and_range(2 ** 30, 2 ** 31 - 1) == 2 ** 30
just_over_a_power_of_two: and_range(3, 4) == 0
""", """
while right > left: right &= right - 1
return right
""", slow="""
answer = left
for n in range(left, right + 1):
    answer &= n
    if not answer: break
return answer
""", wrong=["return left & right"])

P("palindrome-number", "is_palindrome(number)", """
Return True if the number reads the same forwards and backwards. A minus sign counts, so negative numbers never do. Try it without turning the number into text.
121 -> True, but -121 -> False
""", """
example: is_palindrome(121) == True
negative: is_palindrome(-121) == False
ends_with_zero: is_palindrome(10) == False
zero: is_palindrome(0) == True
even_length: is_palindrome(1221) == True
nearly: is_palindrome(1231) == False
zeros_inside: is_palindrome(1000021) == False
""", """
back, left = 0, number
while left > 0: back = back * 10 + left % 10; left //= 10
return back == number
""", wrong=["return str(abs(number)) == str(abs(number))[::-1]", "text = str(number)\nreturn text[0] == text[-1]"])

P("plus-one", "add_one(digits)", """
The list holds the digits of a number. Return the digits of the number that's one bigger.
[1, 2, 9] -> [1, 3, 0]
""", """
example: add_one([1, 2, 9]) == [1, 3, 0]
simple: add_one([4, 3, 2, 1]) == [4, 3, 2, 2]
one_more_digit: add_one([9]) == [1, 0]
all_nines: add_one([9, 9, 9]) == [1, 0, 0, 0]
zero: add_one([0]) == [1]
carrying_on: add_one([8, 9, 9, 9]) == [9, 0, 0, 0]
""", """
for i in range(len(digits) - 1, -1, -1):
    if digits[i] < 9: digits[i] += 1; return digits
    digits[i] = 0
return [1] + digits
""", wrong=["digits[-1] += 1\nreturn digits", "for i in range(len(digits) - 1, -1, -1):\n    if digits[i] < 9: digits[i] += 1; return digits\n    digits[i] = 0\nreturn digits"])

P("factorial-trailing-zeroes", "trailing_zeros(n)", """
Multiply all the numbers from 1 to n. How many zeros does the result end with? The result itself quickly gets far too big to work out.
5 -> 1, because 1 * 2 * 3 * 4 * 5 = 120
""", """
example: trailing_zeros(5) == 1
none: trailing_zeros(3) == 0
nothing_to_multiply: trailing_zeros(0) == 0
twenty_five: trailing_zeros(25) == 6
thirty: trailing_zeros(30) == 7
a_hundred: trailing_zeros(100) == 24
very_big: trailing_zeros(1_000_000) == 249_998
""", """
count = 0
while n: n //= 5; count += n
return count
""", slow="""
result, count = 1, 0
for i in range(2, n + 1): result *= i
while result % 10 == 0: result //= 10; count += 1
return count
""", wrong=["return n // 5", "return n // 5 + n // 25"])

P("sqrtx", "whole_root(number)", """
Return the square root of the number, rounded down. Work it out yourself, without ** or the math module. It must be quick for very big numbers too.
8 -> 2, because 2 * 2 is 4 and 3 * 3 is already 9
""", """
example: whole_root(8) == 2
exact: whole_root(4) == 2
zero: whole_root(0) == 0
one: whole_root(1) == 1
just_below: whole_root(2147395599) == 46339
just_there: whole_root(2147395600) == 46340
very_big: whole_root(10 ** 18 - 1) == 999_999_999
""", """
low, high = 0, number + 1
while high - low > 1:
    middle = (low + high) // 2
    if middle * middle <= number: low = middle
    else: high = middle
return low
""", slow="""
root = 0
while (root + 1) * (root + 1) <= number: root += 1
return root
""", wrong=["return int(number ** 0.5)", "return round(number ** 0.5)"])

P("powx-n", "power(x, n)", """
Return x to the power of n, without ** or pow. n is a whole number, and can be negative. It must be quick even when n is in the billions, so multiplying n times isn't enough.
2 and 10 -> 1024, and 2 and -2 -> 0.25
""", """
example: power(2, 10) == 1024
negative_power: power(2, -2) == 0.25
fraction: round(power(2.1, 3), 5) == 9.261
to_the_power_of_zero: power(5, 0) == 1
negative_number: power(-2, 3) == -8
both_negative: power(-2, -3) == -0.125
odd_power: power(3, 7) == 2187
billions:
  assert power(1, 2_000_000_001) == 1
  assert power(-1, 2_000_000_001) == -1
""", """
if n < 0: return 1 / power(x, -n)
answer = 1
while n:
    if n % 2: answer *= x
    x *= x; n //= 2
return answer
""", slow="""
answer = 1
for _ in range(abs(n)): answer *= x
return answer if n >= 0 else 1 / answer
""", wrong=["n = abs(n); answer = 1\nwhile n:\n    if n % 2: answer *= x\n    x *= x; n //= 2\nreturn answer", "if n < 0: return 1 / power(x, -n)\nif n == 0: return 1\nhalf = power(x, n // 2)\nreturn half * half"])

P("max-points-on-a-line", "most_on_a_line(points)", """
Each point is [x, y], and no two are the same. Return the biggest number of points that lie on one straight line.
""", """
example: most_on_a_line([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]) == 4
all_on_one: most_on_a_line([[1, 1], [2, 2], [3, 3]]) == 3
one_point: most_on_a_line([[0, 0]]) == 1
two_points: most_on_a_line([[0, 0], [5, 7]]) == 2
straight_up: most_on_a_line([[1, 0], [1, 5], [1, 9], [2, 2]]) == 3
flat: most_on_a_line([[0, 4], [3, 4], [9, 4], [1, 1]]) == 3
side_by_side_lines: most_on_a_line([[0, 0], [1, 1], [0, 1], [1, 2]]) == 2
nearly_on_a_line: most_on_a_line([[0, 0], [94911151, 94911150], [94911152, 94911151]]) == 2
above_and_below: most_on_a_line([[1, 5], [1, 0], [1, 9]]) == 3
""", """
if len(points) < 3: return len(points)
best = 2
for i, (a, b) in enumerate(points):
    for j in range(i + 1, len(points)):
        c, d = points[j]
        best = max(best, sum((c - a) * (y - b) == (d - b) * (x - a) for x, y in points))
return best
""", wrong=["best = 1\nfor i, (a, b) in enumerate(points):\n    count = {}\n    for x, y in points[i + 1:]:\n        slope = (y - b) / (x - a) if x != a else None\n        count[slope] = count.get(slope, 1) + 1; best = max(best, count[slope])\nreturn best",
            "from collections import Counter\nif len(points) < 2: return len(points)\nslopes = Counter()\nfor a, b in points[:1]:\n    for x, y in points[1:]: slopes[(y - b) * 1000 // (x - a) if x != a else None] += 1\nreturn max(slopes.values()) + 1"])

P("house-robber", "best_loot(houses)", """
Each number is the money in one house along a street. You can't take from two houses next to each other, because that sets off the alarm. Return the most you can take.
[1, 2, 3, 1] -> 4, from the first and the third
""", """
example: best_loot([1, 2, 3, 1]) == 4
five_houses: best_loot([2, 7, 9, 3, 1]) == 12
one_house: best_loot([5]) == 5
two_houses: best_loot([2, 1]) == 2
two_in_between: best_loot([2, 1, 1, 2]) == 4
nothing_there: best_loot([0, 0]) == 0
long_street: best_loot([1] * 60) == 30
the_richest_isnt_best: best_loot([4, 5, 4]) == 8
""", """
a = b = 0
for n in houses: a, b = b, max(b, a + n)
return b
""", slow="""
def best(i): return 0 if i >= len(houses) else max(best(i + 1), houses[i] + best(i + 2))
return best(0)
""", wrong=["return max(sum(houses[::2]), sum(houses[1::2]))"])

P("longest-increasing-subsequence", "longest_rise(numbers)", """
Leave out as many numbers as you like, without changing the order of the rest, so that what's left keeps getting bigger. Return the most numbers that can be left.
[10, 9, 2, 5, 3, 7, 101, 18] -> 4, for example 2, 3, 7, 18
""", """
example: longest_rise([10, 9, 2, 5, 3, 7, 101, 18]) == 4
with_repeats: longest_rise([0, 1, 0, 3, 2, 3]) == 4
all_equal: longest_rise([7, 7, 7]) == 1
falling: longest_rise([3, 2, 1]) == 1
one_number: longest_rise([4]) == 1
a_big_start_isnt_best: longest_rise([4, 10, 4, 3, 8, 9]) == 3
rising: longest_rise(list(range(500))) == 500
best_one_ends_early: longest_rise([1, 2, 0]) == 2
""", """
from bisect import bisect_left
ends = []
for n in numbers:
    i = bisect_left(ends, n)
    ends[i:i + 1] = [n]
return len(ends)
""", slow="""
def best(i, last):
    if i == len(numbers): return 0
    skip = best(i + 1, last)
    return max(skip, 1 + best(i + 1, numbers[i])) if last is None or numbers[i] > last else skip
return best(0, None)
""", wrong=["best = run = 1\nfor a, b in zip(numbers, numbers[1:]): run = run + 1 if b > a else 1; best = max(best, run)\nreturn best", "from bisect import bisect_right\nends = []\nfor n in numbers:\n    i = bisect_right(ends, n)\n    ends[i:i + 1] = [n]\nreturn len(ends)",
            "count, last = 0, float('-inf')\nfor n in numbers:\n    if n > last: count += 1; last = n\nreturn count"])

P("triangle", "smallest_path(triangle)", """
Each row of the triangle has one number more than the one above. Go from the top to the bottom row. From position i you can go to position i or i + 1 of the next row. Return the smallest sum you can get on the way.
""", """
example: smallest_path([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]) == 11
one_row: smallest_path([[-10]]) == -10
the_smaller_step_isnt_best: smallest_path([[1], [2, 3], [9, 9, 1]]) == 5
negative_numbers: smallest_path([[-1], [2, 3], [1, -1, -3]]) == -1
two_rows: smallest_path([[1], [5, 2]]) == 3
not_the_smallest_of_each_row: smallest_path([[1], [1, 5], [5, 5, 0]]) == 6
tall: smallest_path([[1] * (row + 1) for row in range(60)]) == 60
never_back_to_the_left: smallest_path([[1], [9, 1], [1, 9, 9]]) == 11
""", """
below = triangle[-1][:]
for row in reversed(triangle[:-1]): below = [n + min(below[i], below[i + 1]) for i, n in enumerate(row)]
return below[0]
""", slow="""
def best(row, i): return 0 if row == len(triangle) else triangle[row][i] + min(best(row + 1, i), best(row + 1, i + 1))
return best(0, 0)
""", wrong=["i = total = 0\nfor row in triangle:\n    if i + 1 < len(row) and row[i + 1] < row[i]: i += 1\n    total += row[i]\nreturn total", "return sum(map(min, triangle))"])

P("minimum-path-sum", "cheapest_path(grid)", """
Go from the top left to the bottom right of the grid, moving only right or down. Return the smallest sum of the numbers on the way, including the first and the last.
[[1, 3, 1], [1, 5, 1], [4, 2, 1]] -> 7, along 1, 3, 1, 1, 1
""", """
example: cheapest_path([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
two_rows: cheapest_path([[1, 2, 3], [4, 5, 6]]) == 12
one_number: cheapest_path([[5]]) == 5
one_row: cheapest_path([[1, 2, 3]]) == 6
one_column: cheapest_path([[1], [2], [3]]) == 6
the_smaller_step_isnt_best: cheapest_path([[1, 2, 1], [1, 9, 1], [1, 9, 1]]) == 6
big_grid: cheapest_path([[1] * 20 for _ in range(20)]) == 39
only_right_and_down: cheapest_path([[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]]) == 15
""", """
best = [float("inf")] * len(grid[0]); best[0] = 0
for row in grid:
    for c, n in enumerate(row): best[c] = n + min(best[c], best[c - 1] if c else float("inf"))
return best[-1]
""", slow="""
def best(r, c):
    if r == len(grid) or c == len(grid[0]): return float("inf")
    if r == len(grid) - 1 and c == len(grid[0]) - 1: return grid[r][c]
    return grid[r][c] + min(best(r + 1, c), best(r, c + 1))
return best(0, 0)
""", wrong=["r = c = 0; total = grid[0][0]\nwhile r < len(grid) - 1 or c < len(grid[0]) - 1:\n    if c == len(grid[0]) - 1 or r < len(grid) - 1 and grid[r + 1][c] <= grid[r][c + 1]: r += 1\n    else: c += 1\n    total += grid[r][c]\nreturn total"])

P("unique-paths-ii", "count_paths(grid)", """
Go from the top left to the bottom right of the grid, moving only right or down. A cell with 1 is blocked, and one with 0 is free. Return the number of different ways, which is 0 if the first or last cell is blocked.
""", """
example: count_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
two_by_two: count_paths([[0, 1], [0, 0]]) == 1
start_is_blocked: count_paths([[1, 0], [0, 0]]) == 0
end_is_blocked: count_paths([[0, 0], [0, 1]]) == 0
blocked_row: count_paths([[0, 1, 0]]) == 0
nothing_blocked: count_paths([[0] * 7 for _ in range(3)]) == 28
blocked_edge: count_paths([[0, 1, 0], [0, 0, 0]]) == 1
one_cell: count_paths([[0]]) == 1
big_grid: count_paths([[0] * 18 for _ in range(18)]) == 2_333_606_220
blocked_in_the_first_column: count_paths([[0, 0], [1, 0], [0, 0]]) == 1
""", """
ways = [1] + [0] * (len(grid[0]) - 1)
for row in grid:
    for c, blocked in enumerate(row): ways[c] = 0 if blocked else ways[c] + (ways[c - 1] if c else 0)
return ways[-1]
""", slow="""
def count(r, c):
    if r == len(grid) or c == len(grid[0]) or grid[r][c]: return 0
    if r == len(grid) - 1 and c == len(grid[0]) - 1: return 1
    return count(r + 1, c) + count(r, c + 1)
return count(0, 0)
""", wrong=["ways = [[1] * len(grid[0]) for _ in grid]\nfor r in range(len(grid)):\n    for c in range(len(grid[0])):\n        if grid[r][c]: ways[r][c] = 0\n        elif r and c: ways[r][c] = ways[r - 1][c] + ways[r][c - 1]\nreturn ways[-1][-1]"])

P("interleaving-string", "is_woven(first, second, text)", """
Return True if the text can be made by weaving the other two together: it uses all the letters of both, and the letters of each stay in their own order.
"ab" and "cd" can make "acbd", but not "adbc"
""", """
example: is_woven("aabcc", "dbbca", "aadbbcbcac") == True
not_possible: is_woven("aabcc", "dbbca", "aadbbbaccc") == False
all_empty: is_woven("", "", "") == True
letters_missing: is_woven("a", "b", "a") == False
one_is_empty: is_woven("", "abc", "abc") == True
wrong_order: is_woven("ab", "cd", "bacd") == False
the_first_that_fits_isnt_best: is_woven("aab", "aac", "aacaab") == True
long_texts: is_woven("a" * 25 + "b", "a" * 25 + "c", "a" * 50 + "bd") == False
no_letter_counts_twice: is_woven("ab", "ab", "abba") == False
""", """
if len(first) + len(second) != len(text): return False
ok = [True] + [False] * len(second)
for i in range(len(first) + 1):
    for j in range(len(second) + 1):
        if i or j: ok[j] = i > 0 and ok[j] and first[i - 1] == text[i + j - 1] or j > 0 and ok[j - 1] and second[j - 1] == text[i + j - 1]
return ok[-1]
""", slow="""
if len(first) + len(second) != len(text): return False
def go(i, j):
    if i + j == len(text): return True
    return i < len(first) and first[i] == text[i + j] and go(i + 1, j) or j < len(second) and second[j] == text[i + j] and go(i, j + 1)
return go(0, 0)
""", wrong=["if len(first) + len(second) != len(text): return False\ni = j = 0\nfor c in text:\n    if i < len(first) and first[i] == c: i += 1\n    elif j < len(second) and second[j] == c: j += 1\n    else: return False\nreturn True",
            "return sorted(first + second) == sorted(text)"])

P("edit-distance", "fewest_edits(first, second)", """
An edit adds a letter, removes one, or replaces one with another. Return the fewest edits that turn the first text into the second.
"horse" and "ros" -> 3: horse, rorse, rose, ros
""", """
example: fewest_edits("horse", "ros") == 3
longer: fewest_edits("intention", "execution") == 5
from_nothing: fewest_edits("", "abc") == 3
to_nothing: fewest_edits("ab", "") == 2
the_same: fewest_edits("same", "same") == 0
one_replaced: fewest_edits("a", "b") == 1
one_missing_at_the_start: fewest_edits("abcdef", "bcdef") == 1
swapped_letters: fewest_edits("ab", "ba") == 2
long_texts: fewest_edits("a" * 100, "b" * 100) == 100
""", """
row = list(range(len(second) + 1))
for i, a in enumerate(first, 1):
    old, row = row, [i]
    for j, b in enumerate(second, 1): row.append(min(old[j - 1] + (a != b), old[j] + 1, row[-1] + 1))
return row[-1]
""", slow="""
def fewest(i, j):
    if i == len(first): return len(second) - j
    if j == len(second): return len(first) - i
    if first[i] == second[j]: return fewest(i + 1, j + 1)
    return 1 + min(fewest(i + 1, j + 1), fewest(i + 1, j), fewest(i, j + 1))
return fewest(0, 0)
""", wrong=["return sum(a != b for a, b in zip(first, second)) + abs(len(first) - len(second))"])

P("best-time-to-buy-and-sell-stock-iii", "max_profit(prices)", """
Each number is a share's price on one day. You can buy and sell at most twice, and must sell the first share before you buy the second. Return the biggest total profit, or 0 if there's none.
[3, 3, 5, 0, 0, 3, 1, 4] -> 6, from 0 to 3 and from 1 to 4
""", """
example: max_profit([3, 3, 5, 0, 0, 3, 1, 4]) == 6
once_is_enough: max_profit([1, 2, 3, 4, 5]) == 4
only_falling: max_profit([7, 6, 4, 3, 1]) == 0
one_day: max_profit([1]) == 0
the_best_two_of_three: max_profit([1, 5, 1, 6, 1, 9]) == 13
better_to_wait_through_a_dip: max_profit([1, 5, 4, 9, 2, 8]) == 14
twice_beats_once: max_profit([1, 4, 2, 7]) == 8
many_days: max_profit(list(range(4_000))) == 3_999
""", """
buy1 = buy2 = float("-inf"); sell1 = sell2 = 0
for p in prices: buy1 = max(buy1, -p); sell1 = max(sell1, buy1 + p); buy2 = max(buy2, sell1 - p); sell2 = max(sell2, buy2 + p)
return sell2
""", wrong=["return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))",
            "rises, low = [], prices[0]\nfor a, b in zip(prices, prices[1:] + [-1]):\n    if b < a: rises.append(a - low); low = b\nreturn sum(sorted(rises)[-2:])"])

P("best-time-to-buy-and-sell-stock-iv", "max_profit(k, prices)", """
Each number is a share's price on one day. You can buy and sell at most k times, and must sell each share before you buy the next. Return the biggest total profit, or 0 if there's none.
k = 2 and [3, 2, 6, 5, 0, 3] -> 7, from 2 to 6 and from 0 to 3
""", """
example: max_profit(2, [3, 2, 6, 5, 0, 3]) == 7
once_is_enough: max_profit(2, [2, 4, 1]) == 2
more_than_needed: max_profit(100, [1, 2, 1, 2, 1, 2]) == 3
not_allowed_to_buy: max_profit(0, [1, 9]) == 0
only_once: max_profit(1, [1, 5, 1, 6]) == 5
better_to_wait_through_a_dip: max_profit(2, [1, 5, 4, 9, 2, 8]) == 14
three_times: max_profit(3, [1, 5, 1, 6, 1, 9]) == 17
one_day: max_profit(1, [5]) == 0
twice_beats_once: max_profit(2, [1, 4, 2, 7]) == 8
""", """
buy, sell = [float("-inf")] * (k + 1), [0] * (k + 1)
for p in prices:
    for i in range(1, k + 1): buy[i] = max(buy[i], sell[i - 1] - p); sell[i] = max(sell[i], buy[i] + p)
return sell[k]
""", wrong=["rises, low = [], prices[0]\nfor a, b in zip(prices, prices[1:] + [-1]):\n    if b < a: rises.append(a - low); low = b\nreturn sum(sorted(rises, reverse=True)[:k])", "return sum(sorted((max(0, b - a) for a, b in zip(prices, prices[1:])), reverse=True)[:k])"])

P("maximal-square", "biggest_square(grid)", """
The grid is a list of texts that hold only "0" and "1". Find the biggest square with nothing but ones, and return how many cells it has.
["111", "111", "011"] -> 4
""", """
example: biggest_square(["10100", "10111", "11111", "10010"]) == 4
only_single_ones: biggest_square(["01", "10"]) == 1
no_ones: biggest_square(["0"]) == 0
one_cell: biggest_square(["1"]) == 1
three_by_three: biggest_square(["0111", "1111", "0111"]) == 9
a_wide_block: biggest_square(["1111", "1111"]) == 4
a_hole_in_the_middle: biggest_square(["111", "101", "111"]) == 1
big_grid: biggest_square(["1" * 200] * 200) == 40_000
a_hole_at_the_side: biggest_square(["111", "110", "111"]) == 4
""", """
best, above = 0, [0] * (len(grid[0]) + 1)
for line in grid:
    row = [0]
    for c, cell in enumerate(line): row.append(min(above[c], above[c + 1], row[c]) + 1 if cell == "1" else 0)
    best, above = max(best, max(row)), row
return best * best
""", slow="""
best = 0
for r in range(len(grid)):
    for c in range(len(grid[0])):
        size = 0
        while r + size < len(grid) and c + size < len(grid[0]) and all(grid[i][j] == "1" for i in range(r, r + size + 1) for j in range(c, c + size + 1)): size += 1
        best = max(best, size)
return best * best
""", wrong=["best, above = 0, [0] * (len(grid[0]) + 1)\nfor line in grid:\n    row = [0]\n    for c, cell in enumerate(line): row.append(min(above[c], above[c + 1], row[c]) + 1 if cell == '1' else 0)\n    best, above = max(best, max(row)), row\nreturn best",
            "best, above = 0, [0] * (len(grid[0]) + 1)\nfor line in grid:\n    row = [0]\n    for c, cell in enumerate(line): row.append(min(above[c + 1], row[c]) + 1 if cell == '1' else 0)\n    best, above = max(best, max(row)), row\nreturn best * best"])
