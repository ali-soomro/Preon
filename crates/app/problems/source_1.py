# Problems 1 to 38 of Grind 75. See build.py for the format.
from build import P

P("two-sum", "two_sum(numbers, target)", """
Find the two numbers in the list that add up to the target. Return their positions, in any order. There's always exactly one answer, and one position can't be used twice. It must be quick for long lists too.
[2, 7, 11, 15] and 9 -> [0, 1], because 2 + 7 = 9
""", """
example: sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]
not_at_the_start: sorted(two_sum([3, 2, 4], 6)) == [1, 2]
same_number_twice: sorted(two_sum([3, 3], 6)) == [0, 1]
negative_numbers: sorted(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4]
zeros: sorted(two_sum([0, 4, 3, 0], 0)) == [0, 3]
long_list:
  numbers = list(range(150_000)) + [1_000_000, 2_000_000]
  assert sorted(two_sum(numbers, 3_000_000)) == [150_000, 150_001]
""", """
seen = {}
for i, n in enumerate(numbers):
    if target - n in seen: return [seen[target - n], i]
    seen[n] = i
""", slow="""
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target: return [i, j]
""")

P("valid-parentheses", "is_valid(text)", """
The text contains only the brackets ( ) [ ] { }. Return True if every bracket is closed by the same kind, in the right order. It must be quick for long texts too.
"([])" -> True, but "([)]" -> False
""", """
example: is_valid("()[]{}") == True
nested: is_valid("([{}])") == True
crossed: is_valid("([)]") == False
wrong_kind: is_valid("(]") == False
never_closed: is_valid("(((") == False
closed_too_early: is_valid(")(") == False
long_text: is_valid("(" * 4_000 + ")" * 4_000) == True
only_a_closing_one: is_valid(")") == False
crossed_further_apart: is_valid("([())]") == False
""", """
pairs, stack = {")": "(", "]": "[", "}": "{"}, []
for c in text:
    if c in pairs:
        if not stack or stack.pop() != pairs[c]: return False
    else: stack.append(c)
return not stack
""")

P("merge-two-sorted-lists", "merge(first, second)", """
Both linked lists are already in order. Join them into one list that's in order too, and return its first node. Either list can be empty (None).
1 -> 2 -> 4 and 1 -> 3 -> 4 gives 1 -> 1 -> 2 -> 3 -> 4 -> 4
""", """
example: values(merge(linked(1, 2, 4), linked(1, 3, 4))) == [1, 1, 2, 3, 4, 4]
one_is_empty: values(merge(None, linked(0))) == [0]
all_smaller: values(merge(linked(5, 6), linked(1, 2))) == [1, 2, 5, 6]
negative_numbers: values(merge(linked(-9, 3), linked(-5, 7, 8))) == [-9, -5, 3, 7, 8]
different_lengths: values(merge(linked(2), linked(1, 3, 5, 7))) == [1, 2, 3, 5, 7]
second_is_empty: values(merge(linked(0), None)) == [0]
both_empty_or_not:
  assert values(merge(linked(1), linked(2))) == [1, 2]
  assert merge(None, None) is None
""", """
start = end = ListNode(0)
while first and second:
    if first.val <= second.val: end.next, first = first, first.next
    else: end.next, second = second, second.next
    end = end.next
end.next = first or second
return start.next
""", uses="list")

P("best-time-to-buy-and-sell-stock", "max_profit(prices)", """
Each number is a share's price on one day. Buy on one day and sell on a later day. Return the biggest profit you can make, or 0 if you can't make any. It must be quick for long lists too.
[7, 1, 5, 3, 6, 4] -> 5, buying at 1 and selling at 6
""", """
example: max_profit([7, 1, 5, 3, 6, 4]) == 5
only_falling: max_profit([7, 6, 4, 3, 1]) == 0
lowest_comes_last: max_profit([3, 8, 1]) == 5
one_day: max_profit([5]) == 0
best_after_new_low: max_profit([4, 6, 1, 2, 9]) == 8
many_days: max_profit(list(range(60_000, 0, -1)) + [50_000]) == 49_999
neither_the_lowest_nor_the_highest: max_profit([9, 3, 8, 1, 2]) == 5
""", """
best, low = 0, float("inf")
for p in prices:
    low = min(low, p); best = max(best, p - low)
return best
""", slow="""
best = 0
for i in range(len(prices)):
    for j in range(i + 1, len(prices)):
        best = max(best, prices[j] - prices[i])
return best
""")

P("valid-palindrome", "is_palindrome(text)", """
Return True if the text reads the same forwards and backwards. Only letters and digits count, and capitals don't matter.
"A man, a plan, a canal: Panama" -> True
""", """
example: is_palindrome("A man, a plan, a canal: Panama") == True
not_one: is_palindrome("race a car") == False
nothing_counts: is_palindrome(" ,.") == True
digits_count: is_palindrome("0P") == False
one_letter: is_palindrome("a") == True
even_length: is_palindrome("No on!") == True
underscore_doesnt_count: is_palindrome("ab_a") == True
""", """
kept = [c.lower() for c in text if c.isalnum()]
return kept == kept[::-1]
""")

P("invert-binary-tree", "invert(root)", """
Mirror the tree: swap the left and right side of every node. Return the root, which is None for an empty tree.
""", """
example: level_order(invert(tree(4, 2, 7, 1, 3, 6, 9))) == [4, 7, 2, 9, 6, 3, 1]
small: level_order(invert(tree(2, 1, 3))) == [2, 3, 1]
one_side: level_order(invert(tree(1, 2, None, 3))) == [1, None, 2, None, 3]
uneven: level_order(invert(tree(1, 2, 3, None, 4))) == [1, 3, 2, None, None, 4]
empty_or_not:
  assert level_order(invert(tree(1, 2))) == [1, None, 2]
  assert invert(None) is None
""", """
if root: root.left, root.right = invert(root.right), invert(root.left)
return root
""", uses="tree")

P("valid-anagram", "is_anagram(first, second)", """
Return True if the second text uses exactly the same letters as the first, the same number of times, in any order. It must be quick for long texts too.
"anagram" and "nagaram" -> True
""", """
example: is_anagram("anagram", "nagaram") == True
other_letters: is_anagram("rat", "car") == False
different_counts: is_anagram("aacc", "ccac") == False
different_lengths: is_anagram("ab", "a") == False
same_text: is_anagram("x", "x") == True
long_text: is_anagram("ab" * 50_000, "b" * 50_000 + "a" * 50_000) == True
one_letter_more: is_anagram("a", "ab") == False
other_letters_with_the_same_sum: is_anagram("ad", "bc") == False
""", """
return sorted(first) == sorted(second)
""")

P("binary-search", "search(numbers, target)", """
The numbers are in order and all different. Return the target's position, or -1 if it isn't there. Halve what's left to search each time, instead of looking at every number. Taking a slice counts as looking at everything in it.
[-1, 0, 3, 5, 9, 12] and 9 -> 4
""", """
example: search([-1, 0, 3, 5, 9, 12], 9) == 4
not_there: search([-1, 0, 3, 5, 9, 12], 2) == -1
first: search([1, 2, 3], 1) == 0
last: search([1, 2, 3], 3) == 2
one_number: search([5], -5) == -1
few_looks:
  numbers = Counted(list(range(100_000)))
  assert search(numbers, 77_777) == 77_777
  assert numbers.looks < 100, f"looked at {numbers.looks} numbers"
too_big: search([1, 2, 3], 4) == -1
empty_list: search([], 5) == -1
""", """
low, high = 0, len(numbers) - 1
while low <= high:
    middle = (low + high) // 2
    if numbers[middle] == target: return middle
    if numbers[middle] < target: low = middle + 1
    else: high = middle - 1
return -1
""", helpers="""
class Counted:
    """ + '"""Like a list, but it counts how many numbers are looked at."""' + """

    def __init__(self, items):
        self.items, self.looks = items, 0

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        self.looks += len(self.items[i]) if isinstance(i, slice) else 1
        return self.items[i]
""", slow="""
for i, n in enumerate(numbers):
    if n == target: return i
return -1
""")

P("flood-fill", "flood_fill(image, row, column, color)", """
The image is a grid of colour numbers. Like the paint bucket in a drawing app, start at one pixel and recolour it, together with all pixels of the same old colour that are connected to it up, down, left or right. Return the image.
""", """
example: flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
already_that_color: flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0) == [[0, 0, 0], [0, 0, 0]]
corners_dont_connect: flood_fill([[1, 0], [0, 1]], 0, 0, 5) == [[5, 0], [0, 1]]
one_pixel: flood_fill([[3]], 0, 0, 4) == [[4]]
around_a_wall: flood_fill([[1, 0, 1], [1, 0, 1], [1, 1, 1]], 0, 0, 7) == [[7, 0, 7], [7, 0, 7], [7, 7, 7]]
wide_picture: flood_fill([[1, 1, 1, 1], [0, 0, 0, 1]], 1, 3, 2) == [[2, 2, 2, 2], [0, 0, 0, 2]]
""", """
old, waiting = image[row][column], [(row, column)]
if old == color: return image
while waiting:
    r, c = waiting.pop()
    if 0 <= r < len(image) and 0 <= c < len(image[0]) and image[r][c] == old:
        image[r][c] = color
        waiting += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
return image
""")

P("maximum-subarray", "max_sum(numbers)", """
Choose one or more numbers that are next to each other, so that their sum is as big as possible. Return that sum. It must be quick for long lists too.
[-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6, from 4, -1, 2, 1
""", """
example: max_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
one_number: max_sum([1]) == 1
all_of_them: max_sum([5, 4, -1, 7, 8]) == 23
only_negative: max_sum([-3, -1, -2]) == -1
two_groups: max_sum([8, -20, 5, 5]) == 10
long_list: max_sum([1, -2] * 30_000 + [3, 4]) == 7
""", """
best = here = numbers[0]
for n in numbers[1:]:
    here = max(n, here + n); best = max(best, here)
return best
""", slow="""
best = numbers[0]
for i in range(len(numbers)):
    total = 0
    for j in range(i, len(numbers)):
        total += numbers[j]; best = max(best, total)
return best
""")

P("lowest-common-ancestor-of-a-binary-search-tree", "common_ancestor(root, p, q)", """
In a binary search tree, everything on a node's left is smaller and everything on its right is bigger. p and q are two of its nodes. Return the lowest node that has both of them below it. A node counts as being below itself.
""", """
example:
  root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
  assert common_ancestor(root, find(root, 2), find(root, 8)) is root
one_is_the_answer:
  root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
  assert common_ancestor(root, find(root, 2), find(root, 4)) is find(root, 2)
deeper_down:
  root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
  assert common_ancestor(root, find(root, 5), find(root, 3)) is find(root, 4)
two_nodes:
  root = tree(2, 1)
  assert common_ancestor(root, find(root, 1), root) is root
different_depths:
  root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
  assert common_ancestor(root, find(root, 3), find(root, 0)) is find(root, 2)
root_is_one_of_them:
  root = tree(6, 2, 8, 0, 4, 7, 9, None, None, 3, 5)
  assert common_ancestor(root, root, find(root, 2)) is root
  assert common_ancestor(root, find(root, 8), root) is root
""", """
while root:
    if p.val < root.val and q.val < root.val: root = root.left
    elif p.val > root.val and q.val > root.val: root = root.right
    else: return root
""", uses="tree")

P("insert-interval", "insert(intervals, new)", """
Each interval is [start, end]. They're in order and don't overlap. Add the new one, joining any that now overlap or touch, and return the list, still in order.
[[1, 3], [6, 9]] and [2, 5] -> [[1, 5], [6, 9]]
""", """
example: insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
joins_several: insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
first_one: insert([], [5, 7]) == [[5, 7]]
fits_inside: insert([[1, 9]], [2, 3]) == [[1, 9]]
at_the_start: insert([[5, 6]], [1, 2]) == [[1, 2], [5, 6]]
at_the_end: insert([[1, 2]], [5, 6]) == [[1, 2], [5, 6]]
touching: insert([[1, 2], [6, 8]], [2, 6]) == [[1, 8]]
new_one_starts_earlier: insert([[3, 5]], [1, 4]) == [[1, 5]]
in_between: insert([[1, 2], [8, 9], [12, 14]], [4, 5]) == [[1, 2], [4, 5], [8, 9], [12, 14]]
""", """
start, end = new
before = [i for i in intervals if i[1] < start]
after = [i for i in intervals if i[0] > end]
for a, b in intervals[len(before):len(intervals) - len(after)]:
    start, end = min(start, a), max(end, b)
return before + [[start, end]] + after
""")

P("01-matrix", "distances(grid)", """
The grid contains only 0 and 1, with at least one 0. Return a grid of the same size that says how many steps each cell is from the nearest 0. A step goes up, down, left or right. The grid can be big, so searching from every cell is too slow.
[[0, 0, 0], [0, 1, 0], [1, 1, 1]] -> [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
""", """
example: distances([[0, 0, 0], [0, 1, 0], [1, 1, 1]]) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
one_row: distances([[1, 1, 0, 1]]) == [[2, 1, 0, 1]]
from_the_corner: distances([[1, 1, 1], [1, 1, 1], [1, 1, 0]]) == [[4, 3, 2], [3, 2, 1], [2, 1, 0]]
two_zeros: distances([[0, 1, 1, 1, 0]]) == [[0, 1, 2, 1, 0]]
big_grid:
  size = 220
  grid = [[1] * size for _ in range(size)]
  grid[0][0] = 0
  assert distances(grid)[-1][-1] == 2 * (size - 1)
""", """
rows, columns = len(grid), len(grid[0])
answer = [[0 if cell == 0 else None for cell in row] for row in grid]
waiting = [(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 0]
for r, c in waiting:
    for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= a < rows and 0 <= b < columns and answer[a][b] is None:
            answer[a][b] = answer[r][c] + 1; waiting.append((a, b))
return answer
""", slow="""
def one(r, c):
    waiting, seen = [(r, c, 0)], {(r, c)}
    for r, c, d in waiting:
        if grid[r][c] == 0: return d
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < len(grid) and 0 <= b < len(grid[0]) and (a, b) not in seen:
                seen.add((a, b)); waiting.append((a, b, d + 1))
return [[one(r, c) for c in range(len(grid[0]))] for r in range(len(grid))]
""")

P("k-closest-points-to-origin", "closest(points, k)", """
Each point is [x, y]. Return the k points that are nearest to [0, 0], in any order. Distance is measured in a straight line. There's never a tie for the last place.
[[1, 3], [-2, 2]] and 1 -> [[-2, 2]]
""", """
example: sorted(closest([[1, 3], [-2, 2]], 1)) == [[-2, 2]]
two_points: sorted(closest([[3, 3], [5, -1], [-2, 4]], 2)) == [[-2, 4], [3, 3]]
all_of_them: sorted(closest([[1, 1], [0, 0]], 2)) == [[0, 0], [1, 1]]
straight_line_distance: sorted(closest([[3, 3], [0, 5]], 1)) == [[3, 3]]
both_numbers_count: sorted(closest([[4, 4], [0, 5]], 1)) == [[0, 5]]
equally_far: sorted(closest([[0, 1], [5, 5], [1, 0]], 2)) == [[0, 1], [1, 0]]
""", """
return sorted(points, key=lambda p: p[0] ** 2 + p[1] ** 2)[:k]
""")

P("balanced-binary-tree", "is_balanced(root)", """
Return True if, at every node in the tree, the heights of the left and right side differ by at most 1. An empty tree is balanced.
""", """
example: is_balanced(tree(3, 9, 20, None, None, 15, 7)) == True
too_deep_on_one_side: is_balanced(tree(1, 2, 2, 3, 3, None, None, 4, 4)) == False
empty: is_balanced(None) == True
only_wrong_further_down: is_balanced(tree(1, 2, 2, 3, None, None, 3, 4, None, None, 4)) == False
one_node: is_balanced(tree(1)) == True
problem_deep_on_the_right: is_balanced(tree(1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8)) == False
problem_deep_on_the_left: is_balanced(tree(1, 2, 3, 4, None, 5, 6, 7, None, None, None, 8)) == False
ends_differ_by_two: is_balanced(tree(1, 2, 3, 4, 5, 6, None, 7)) == True
""", """
def height(node):
    if not node: return 0
    a, b = height(node.left), height(node.right)
    return -1 if a < 0 or b < 0 or abs(a - b) > 1 else max(a, b) + 1
return height(root) >= 0
""", uses="tree")

P("linked-list-cycle", "has_cycle(head)", """
Return True if following next from the first node would go round in a loop forever, and False if it reaches the end. Try to do it without remembering every node.
""", """
example:
  head = linked(3, 2, 0, -4)
  head.next.next.next.next = head.next
  assert has_cycle(head) == True
no_loop: has_cycle(linked(1, 2, 3)) == False
to_itself:
  head = linked(1)
  head.next = head
  assert has_cycle(head) == True
one_node: has_cycle(linked(1)) == False
empty: has_cycle(None) == False
equal_values: has_cycle(linked(1, 1, 1, 1)) == False
long_without_a_loop: has_cycle(linked(*range(20_000))) == False
""", """
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
    if slow is fast: return True
return False
""", uses="list")

P("implement-queue-using-stacks", "class MyQueue", """
Build a queue, where the first thing added is the first to come out. Inside, use only two lists as stacks: append and pop at the end.
""", """
example:
  queue = MyQueue()
  queue.push(1)
  queue.push(2)
  assert queue.peek() == 1
  assert queue.pop() == 1
  assert queue.empty() == False
in_order:
  queue = MyQueue()
  for i in range(5):
      queue.push(i)
  assert [queue.pop() for _ in range(5)] == [0, 1, 2, 3, 4]
mixed:
  queue = MyQueue()
  queue.push(1)
  queue.push(2)
  assert queue.pop() == 1
  queue.push(3)
  assert [queue.pop(), queue.pop()] == [2, 3]
  assert queue.empty() == True
starts_empty: MyQueue().empty() == True
not_empty_after_adding:
  queue = MyQueue()
  queue.push(1)
  assert queue.empty() == False
looking_in_between:
  queue = MyQueue()
  queue.push(1)
  queue.push(2)
  assert queue.pop() == 1
  queue.push(3)
  assert queue.peek() == 2
  assert [queue.pop(), queue.pop()] == [2, 3]
empty_next_to_a_full_one:
  queue = MyQueue()
  other = MyQueue()
  other.push(1)
  assert queue.empty() == True
  assert other.empty() == False
""", """
class MyQueue:
    def __init__(self): self.inbox, self.outbox = [], []
    def push(self, x): self.inbox.append(x)
    def peek(self):
        if not self.outbox:
            while self.inbox: self.outbox.append(self.inbox.pop())
        return self.outbox[-1]
    def pop(self):
        self.peek(); return self.outbox.pop()
    def empty(self): return not self.inbox and not self.outbox
""", starter="""
class MyQueue:
    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        # Remove the first one and return it.
        pass

    def peek(self):
        # Return the first one, but leave it there.
        pass

    def empty(self):
        pass
""")

P("first-bad-version", "first_bad(n, is_bad)", """
Versions are numbered 1 to n. From one version on, all of them are bad. is_bad(version) tells you whether one is. Return the first bad version, asking as few times as you can.
n = 5 with 4 and 5 bad -> 4
""", """
example: first_bad(5, lambda version: version >= 4) == 4
only_one: first_bad(1, lambda version: True) == 1
all_bad: first_bad(10, lambda version: version >= 1) == 1
only_the_last: first_bad(10, lambda version: version >= 10) == 10
few_questions:
  asked = []
  def is_bad(version):
      asked.append(version)
      return version >= 1_702_766
  assert first_bad(2_000_000, is_bad) == 1_702_766
  assert len(asked) < 60, f"asked {len(asked)} times"
every_place:
  for n in range(1, 20):
      for bad in range(1, n + 1):
          assert first_bad(n, lambda version: version >= bad) == bad
""", """
low, high = 1, n
while low < high:
    middle = (low + high) // 2
    if is_bad(middle): high = middle
    else: low = middle + 1
return low
""", slow="""
for v in range(1, n + 1):
    if is_bad(v): return v
""")

P("ransom-note", "can_write(note, magazine)", """
You cut letters out of a magazine to write a note. Return True if the magazine has enough of every letter. Each letter can be used only once.
"aa" from "aab" -> True, but "aa" from "ab" -> False
""", """
example: can_write("aa", "aab") == True
not_enough: can_write("aa", "ab") == False
missing_letter: can_write("a", "b") == False
exactly_enough: can_write("abc", "cba") == True
longer_note: can_write("aaa", "a") == False
second_letter_is_missing: can_write("ab", "a") == False
others_in_between: can_write("ac", "abc") == True
""", """
return all(note.count(c) <= magazine.count(c) for c in set(note))
""")

P("longest-substring-without-repeating-characters", "longest(text)", """
Return the length of the longest piece of the text in which no character appears twice. The piece must be unbroken. It must be quick for long texts too.
"abcabcbb" -> 3, from "abc"
""", """
example: longest("abcabcbb") == 3
all_the_same: longest("bbbbb") == 1
must_be_unbroken: longest("pwwkew") == 3
empty: longest("") == 0
repeat_far_back: longest("abba") == 2
spaces_and_symbols: longest("a b!a") == 4
long_text:
  text = "".join(chr(200 + i) for i in range(7_000)) * 8
  assert longest(text) == 7_000
part_can_stay: longest("dvdf") == 3
""", """
last, start, best = {}, 0, 0
for i, c in enumerate(text):
    if last.get(c, -1) >= start: start = last[c] + 1
    last[c] = i; best = max(best, i - start + 1)
return best
""", slow="""
best = 0
for i in range(len(text)):
    for j in range(i + 1, len(text) + 1):
        if len(set(text[i:j])) == j - i: best = max(best, j - i)
return best
""")

P("3sum", "three_sum(numbers)", """
Find every group of three numbers from the list that add up to 0. Each position can be used once per group. Return each different group once. The order of the groups, and of the numbers in them, doesn't matter. It must be quick for long lists too.
[-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
""", """
example: groups(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]
none: groups(three_sum([0, 1, 1])) == []
zeros: groups(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]
no_repeats: groups(three_sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]
several: groups(three_sum([-4, -2, -2, 0, 2, 2, 4])) == [[-4, 0, 4], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]
long_list: groups(three_sum(list(range(1, 1_500)) + [-3])) == [[-3, 1, 2]]
many_repeats: groups(three_sum([-2, 0, 0, 0, 2, 2, 2])) == [[-2, 0, 2], [0, 0, 0]]
""", """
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
""", helpers="""
def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)
""", slow="""
found = set()
n = len(numbers)
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if numbers[i] + numbers[j] + numbers[k] == 0: found.add(tuple(sorted((numbers[i], numbers[j], numbers[k]))))
return [list(g) for g in found]
""")

P("binary-tree-level-order-traversal", "levels(root)", """
Return the tree's values level by level, from the top down. Each level is a list, from left to right. An empty tree gives an empty list.
""", """
example: levels(tree(3, 9, 20, None, None, 15, 7)) == [[3], [9, 20], [15, 7]]
one_node: levels(tree(1)) == [[1]]
empty: levels(None) == []
one_side: levels(tree(1, 2, None, 3)) == [[1], [2], [3]]
gaps: levels(tree(1, 2, 3, None, 4, None, 5)) == [[1], [2, 3], [4, 5]]
equal_values_and_zero: levels(tree(5, 0, 5, None, 5)) == [[5], [0, 5], [5]]
""", """
answer, now = [], [root] if root else []
while now:
    answer.append([n.val for n in now])
    now = [c for n in now for c in (n.left, n.right) if c]
return answer
""", uses="tree")

P("clone-graph", "clone(node)", """
Every node has a value and a list of neighbours, and you can get from any node to all the others. Copy the whole graph. The copy must consist of new nodes only. Return the copy of the node you're given, or None if there isn't one. The values are all different.
""", """
example: check_copy([[1, 3], [0, 2], [1, 3], [0, 2]])
one_node: check_copy([[]])
two_nodes: check_copy([[1], [0]])
everyone_connected: check_copy([[1, 2, 3], [0, 2, 3], [0, 1, 3], [0, 1, 2]])
in_a_row: check_copy([[1], [0, 2], [1, 3], [2]])
empty_or_not:
  check_copy([[]])
  assert clone(None) is None
""", """
if not node: return None
copies, waiting = {node: Node(node.val)}, [node]
for old in waiting:
    for other in old.neighbors:
        if other not in copies: copies[other] = Node(other.val); waiting.append(other)
        copies[old].neighbors.append(copies[other])
return copies[node]
""", before="""
class Node:
    def __init__(self, val, neighbors=None):
        self.val = val
        self.neighbors = neighbors or []
""", helpers="""
def check_copy(links):
    # links[0] lists the positions of the first node's neighbours, and so on.
    nodes = [Node(i + 1) for i in range(len(links))]
    for node, others in zip(nodes, links):
        node.neighbors = [nodes[other] for other in others]
    copy = clone(nodes[0])
    assert copy is not None, "clone didn't return anything"
    assert copy.val == 1, f"clone returned the copy of node {copy.val}, not of the node it got"
    seen, waiting = {copy.val: copy}, [copy]
    for node in waiting:
        assert node not in nodes, f"node {node.val} is an original, not a copy"
        for other in node.neighbors:
            assert seen.get(other.val, other) is other, f"node {other.val} was copied twice"
            if other.val not in seen:
                seen[other.val] = other
                waiting.append(other)
    found = [sorted(other.val - 1 for other in seen[i + 1].neighbors) if i + 1 in seen else None for i in range(len(links))]
    assert found == [sorted(others) for others in links]
    assert [[nodes.index(other) for other in node.neighbors] for node in nodes] == links, "the original was changed"
    waiting = [clone(nodes[0])]
    for node in waiting:
        assert node not in seen.values(), "a second copy of the same graph has nodes of the first one"
        waiting.extend(other for other in node.neighbors if other not in waiting)
""")

P("evaluate-reverse-polish-notation", "evaluate(tokens)", """
In this notation, an operator comes after its two numbers: 3 + 4 is written 3 4 +. Work out the result. The operators are + - * /, and division drops everything after the decimal point, so -7 / 2 is -3. All the numbers stay below a billion.
["2", "1", "+", "3", "*"] -> 9, which is (2 + 1) * 3
""", """
example: evaluate(["2", "1", "+", "3", "*"]) == 9
division: evaluate(["4", "13", "5", "/", "+"]) == 6
one_number: evaluate(["-42"]) == -42
order_matters: evaluate(["5", "3", "-"]) == 2
rounds_towards_zero: evaluate(["-7", "2", "/"]) == -3
long_one: evaluate(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
negative_without_a_rest: evaluate(["-6", "2", "/"]) == -3
both_negative: evaluate(["-7", "-2", "/"]) == 3
""", """
stack = []
for t in tokens:
    if t in "+-*/":
        b, a = stack.pop(), stack.pop()
        stack.append(a + b if t == "+" else a - b if t == "-" else a * b if t == "*" else int(a / b))
    else: stack.append(int(t))
return stack[0]
""")

P("course-schedule", "can_finish(count, needs)", """
Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b before you can take a. Return True if it's possible to finish them all.
2 courses with [[1, 0]] -> True, but with [[1, 0], [0, 1]] -> False
""", """
example: can_finish(2, [[1, 0]]) == True
each_needs_the_other: can_finish(2, [[1, 0], [0, 1]]) == False
no_rules: can_finish(3, []) == True
bigger_circle: can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) == False
shared_need: can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True
separate_groups: can_finish(5, [[1, 0], [3, 4], [4, 3]]) == False
needs_a_higher_number: can_finish(3, [[0, 1], [1, 2]]) == True
several_needs_each: can_finish(4, [[1, 2], [2, 1], [1, 0], [3, 1]]) == False
""", """
waiting_for = [0] * count; opens = [[] for _ in range(count)]
for a, b in needs: waiting_for[a] += 1; opens[b].append(a)
ready = [c for c in range(count) if not waiting_for[c]]
for c in ready:
    for a in opens[c]:
        waiting_for[a] -= 1
        if not waiting_for[a]: ready.append(a)
return len(ready) == count
""")

P("implement-trie-prefix-tree", "class Trie", """
Build a word store. search says whether that exact word was added. starts_with says whether any added word begins with that text. Keep the words as a tree of letters, so words with the same beginning share it.
""", """
example:
  trie = Trie()
  trie.insert("apple")
  assert trie.search("apple") == True
  assert trie.search("app") == False
  assert trie.starts_with("app") == True
  trie.insert("app")
  assert trie.search("app") == True
nothing_added:
  trie = Trie()
  assert trie.search("a") == False
  assert trie.starts_with("a") == False
longer_than_the_word:
  trie = Trie()
  trie.insert("car")
  assert trie.search("cart") == False
  assert trie.starts_with("cart") == False
several_words:
  trie = Trie()
  for word in ["tea", "ten", "to"]:
      trie.insert(word)
  assert [trie.search(word) for word in ["tea", "te", "ten", "to", "t"]] == [True, False, True, True, False]
one_inside_another:
  trie = Trie()
  for word in ["apple", "app", "apply"]:
      trie.insert(word)
  assert [trie.search("apple"), trie.search("app"), trie.starts_with("apple")] == [True, True, True]
letters_of_another_one:
  trie = Trie()
  other = Trie()
  other.insert("zoo")
  assert trie.starts_with("z") == False
  assert trie.search("zoo") == False
  assert other.starts_with("z") == True
""", """
class Trie:
    def __init__(self): self.root = {}
    def insert(self, word):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node["end"] = True
    def walk(self, text):
        node = self.root
        for c in text:
            if c not in node: return None
            node = node[c]
        return node
    def search(self, word):
        node = self.walk(word); return node is not None and "end" in node
    def starts_with(self, prefix): return self.walk(prefix) is not None
""", starter="""
class Trie:
    def __init__(self):
        pass

    def insert(self, word):
        pass

    def search(self, word):
        pass

    def starts_with(self, prefix):
        pass
""")

P("coin-change", "coin_change(coins, amount)", """
You have as many of each coin as you like. Return the smallest number of coins that make exactly the amount, or -1 if it can't be done. It must be quick for big amounts too.
[1, 2, 5] and 11 -> 3, from 5 + 5 + 1
""", """
example: coin_change([1, 2, 5], 11) == 3
impossible: coin_change([2], 3) == -1
nothing_to_pay: coin_change([1], 0) == 0
biggest_first_is_wrong: coin_change([1, 3, 4], 6) == 2
not_in_order: coin_change([5, 2], 9) == 3
large_amount: coin_change([186, 419, 83, 408], 6_249) == 20
coin_is_too_big: coin_change([9], 7) == -1
""", """
best = [0] + [float("inf")] * amount
for a in range(1, amount + 1):
    best[a] = min((best[a - c] + 1 for c in coins if c <= a), default=float("inf"))
return best[amount] if best[amount] < float("inf") else -1
""", slow="""
def go(left):
    if left == 0: return 0
    return min((go(left - c) + 1 for c in coins if c <= left), default=float("inf"))
found = go(amount)
return found if found < float("inf") else -1
""")

P("product-of-array-except-self", "products(numbers)", """
For each position, multiply all the other numbers together. Return those products in the same order. Don't use division. It must be quick for long lists too.
[1, 2, 3, 4] -> [24, 12, 8, 6]
""", """
example: products([1, 2, 3, 4]) == [24, 12, 8, 6]
one_zero: products([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
two_zeros: products([0, 4, 0]) == [0, 0, 0]
two_numbers: products([5, 7]) == [7, 5]
long_list: products([1, -1] * 25_000) == [1, -1] * 25_000
very_big_numbers: products([1_000_000_007, 1_000_000_009, 3]) == [3 * 1_000_000_009, 3 * 1_000_000_007, 1_000_000_007 * 1_000_000_009]
""", """
answer, before = [], 1
for n in numbers: answer.append(before); before *= n
after = 1
for i in range(len(numbers) - 1, -1, -1): answer[i] *= after; after *= numbers[i]
return answer
""", slow="""
answer = []
for i in range(len(numbers)):
    total = 1
    for j in range(len(numbers)):
        if i != j: total *= numbers[j]
    answer.append(total)
return answer
""")

P("climbing-stairs", "ways(steps)", """
You climb a staircase, taking 1 or 2 steps at a time. Return how many different ways there are to get exactly to the top. It must be quick for many steps too.
3 steps -> 3 ways: 1+1+1, 1+2 and 2+1
""", """
example: ways(3) == 3
one_step: ways(1) == 1
two_steps: ways(2) == 2
five_steps: ways(5) == 8
many_steps: ways(45) == 1_836_311_903
""", """
a, b = 1, 1
for _ in range(steps): a, b = b, a + b
return a
""", slow="""
return 1 if steps < 2 else ways(steps - 1) + ways(steps - 2)
""")

P("longest-palindrome", "longest(letters)", """
Use as many of the letters as you can to build a text that reads the same in both directions. Return its length. Capital and small letters are different.
"abccccdd" -> 7, for example "dccaccd"
""", """
example: longest("abccccdd") == 7
one_letter: longest("a") == 1
all_pairs: longest("bbcc") == 4
capitals_differ: longest("Aa") == 1
two_odd_groups: longest("aaabbb") == 5
""", """
odd = sum(letters.count(c) % 2 for c in set(letters))
return len(letters) - max(0, odd - 1)
""")

P("min-stack", "class MinStack", """
Build a stack that also knows its smallest value. Every method must be quick, however much is on the stack, so don't search it for the smallest.
""", """
example:
  stack = MinStack()
  for x in [-2, 0, -3]:
      stack.push(x)
  assert stack.get_min() == -3
  stack.pop()
  assert stack.top() == 0
  assert stack.get_min() == -2
smallest_twice:
  stack = MinStack()
  for x in [1, 0, 0]:
      stack.push(x)
  stack.pop()
  assert stack.get_min() == 0
growing:
  stack = MinStack()
  for x in [1, 2, 3]:
      stack.push(x)
  assert (stack.top(), stack.get_min()) == (3, 1)
quick:
  stack = MinStack()
  for x in range(60_000):
      stack.push(x)
      assert stack.get_min() == 0
smallest_stays:
  stack = MinStack()
  stack.push(1)
  stack.push(2)
  stack.pop()
  assert stack.get_min() == 1
each_has_its_own_smallest:
  stack = MinStack()
  second = MinStack()
  stack.push(3)
  second.push(1)
  assert [stack.get_min(), stack.top()] == [3, 3]
  second.push(7)
  stack.push(5)
  assert [second.get_min(), second.top()] == [1, 7]
  assert [stack.get_min(), stack.top()] == [3, 5]
emptied_and_used_again:
  stack = MinStack()
  stack.push(1)
  stack.pop()
  stack.push(5)
  assert stack.get_min() == 5
quick_when_removing:
  stack = MinStack()
  for x in range(60_000, 0, -1):
      stack.push(x)
  for x in range(1, 60_000):
      assert stack.get_min() == x
      stack.pop()
""", """
class MinStack:
    def __init__(self): self.items = []
    def push(self, x): self.items.append((x, min(x, self.items[-1][1]) if self.items else x))
    def pop(self): self.items.pop()
    def top(self): return self.items[-1][0]
    def get_min(self): return self.items[-1][1]
""", slow="""
class MinStack:
    def __init__(self): self.items = []
    def push(self, x): self.items.append(x)
    def pop(self): self.items.pop()
    def top(self): return self.items[-1]
    def get_min(self): return min(self.items)
""", starter="""
class MinStack:
    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        # Remove the last one. Nothing needs to be returned.
        pass

    def top(self):
        pass

    def get_min(self):
        pass
""", wrong=["""
class MinStack:
    def __init__(self): self.items = []
    def push(self, x):
        MinStack.smallest = min(x, MinStack.smallest) if self.items else x
        self.items.append((x, MinStack.smallest))
    def pop(self):
        self.items.pop()
        if self.items: MinStack.smallest = self.items[-1][1]
    def top(self): return self.items[-1][0]
    def get_min(self): return MinStack.smallest
"""])

P("reverse-linked-list", "reverse(head)", """
Turn the linked list around, and return its new first node. An empty list is None.
1 -> 2 -> 3 becomes 3 -> 2 -> 1
""", """
example: values(reverse(linked(1, 2, 3, 4, 5))) == [5, 4, 3, 2, 1]
two_nodes: values(reverse(linked(1, 2))) == [2, 1]
one_node: values(reverse(linked(7))) == [7]
longer: values(reverse(linked(*range(500)))) == list(range(499, -1, -1))
empty_or_not:
  assert values(reverse(linked(1, 2))) == [2, 1]
  assert reverse(None) is None
""", """
before = None
while head: head.next, before, head = before, head, head.next
return before
""", uses="list")

P("validate-binary-search-tree", "is_search_tree(root)", """
Return True if, for every node, everything on its left is smaller and everything on its right is bigger. That includes nodes further down, not just the two directly below. The values can be as small and as big as fits in 32 bits.
""", """
example: is_search_tree(tree(2, 1, 3)) == True
wrong_side: is_search_tree(tree(5, 1, 4, None, None, 3, 6)) == False
wrong_further_down: is_search_tree(tree(5, 4, 6, None, None, 3, 7)) == False
equal_isnt_allowed: is_search_tree(tree(2, 2)) == False
deeper: is_search_tree(tree(8, 3, 10, 1, 6, None, 14, None, None, 4, 7)) == True
one_node: is_search_tree(tree(1)) == True
too_big_for_the_root: is_search_tree(tree(5, 3, 7, 1, 6)) == False
three_levels_down: is_search_tree(tree(5, 1, None, None, 3, 2, 6)) == False
equal_on_the_right: is_search_tree(tree(2, None, 2)) == False
zero_is_a_limit_too: is_search_tree(tree(0, None, -1)) == False
negative_root: is_search_tree(tree(-5)) == True
""", """
def ok(node, low, high):
    return not node or (low < node.val < high and ok(node.left, low, node.val) and ok(node.right, node.val, high))
return ok(root, float("-inf"), float("inf"))
""", uses="tree")

P("number-of-islands", "count_islands(grid)", """
In the grid, "1" is land and "0" is water. Land that connects up, down, left or right belongs to the same island. Return the number of islands.
""", """
example: count_islands(["11000", "11000", "00100", "00011"]) == 3
one_island: count_islands(["11110", "11010", "11000", "00000"]) == 1
only_water: count_islands(["000", "000"]) == 0
corners_dont_connect: count_islands(["101", "010", "101"]) == 5
ring: count_islands(["111", "101", "111"]) == 1
joined_from_the_left: count_islands(["01", "11"]) == 1
joined_from_below: count_islands(["101", "111"]) == 1
""", """
land = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "1"}
count = 0
while land:
    count += 1; waiting = [land.pop()]
    while waiting:
        r, c = waiting.pop()
        for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if p in land: land.remove(p); waiting.append(p)
return count
""", helpers="", before="""
# The grid is a list of lists, such as [["1", "0"], ["0", "1"]].
""", wrap=("count_islands([", "count_islands(cells([", "])", "]))"), wrap_helper="""
def cells(rows):
    return [list(row) for row in rows]
""")

P("rotting-oranges", "minutes(grid)", """
In the grid, 0 is empty, 1 is a fresh orange and 2 is a rotten one. Every minute, fresh oranges directly above, below, left or right of a rotten one go rotten too. Return how many minutes it takes until none are fresh, or -1 if that never happens.
""", """
example: minutes([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == 4
out_of_reach: minutes([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
none_fresh: minutes([[0, 2]]) == 0
no_oranges: minutes([[0]]) == 0
from_two_sides: minutes([[2, 1, 1, 1, 2]]) == 2
only_fresh: minutes([[1]]) == -1
upwards: minutes([[1], [2]]) == 1
""", """
fresh = {(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 1}
now, time = [(r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == 2], 0
while fresh and now:
    new = {p for r, c in now for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)) if p in fresh}
    fresh -= new; now = new; time += 1
return -1 if fresh else time
""")

P("search-in-rotated-sorted-array", "search(numbers, target)", """
The numbers were in order, and then some from the start were moved to the end: [0, 1, 2, 4, 5] could be [4, 5, 0, 1, 2]. They're all different. Return the target's position, or -1. Look at as few numbers as you can.
[4, 5, 6, 7, 0, 1, 2] and 0 -> 4
""", """
example: search([4, 5, 6, 7, 0, 1, 2], 0) == 4
not_there: search([4, 5, 6, 7, 0, 1, 2], 3) == -1
one_number: search([1], 1) == 0
not_moved: search([1, 2, 3, 4], 4) == 3
two_numbers: search([3, 1], 1) == 1
every_one:
  numbers = [6, 7, 9, 1, 2, 3, 5]
  assert [search(numbers, n) for n in numbers] == [0, 1, 2, 3, 4, 5, 6]
few_looks:
  numbers = Counted(list(range(50_000, 100_000)) + list(range(50_000)))
  assert search(numbers, 40_000) == 90_000
  assert numbers.looks < 200, f"looked at {numbers.looks} numbers"
""", """
low, high = 0, len(numbers) - 1
while low <= high:
    middle = (low + high) // 2; m = numbers[middle]
    if m == target: return middle
    if numbers[low] <= m:
        if numbers[low] <= target < m: high = middle - 1
        else: low = middle + 1
    elif m < target <= numbers[high]: low = middle + 1
    else: high = middle - 1
return -1
""", helpers="""
class Counted:
    """ + '"""Like a list, but it counts how many numbers are looked at."""' + """

    def __init__(self, items):
        self.items, self.looks = items, 0

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        self.looks += len(self.items[i]) if isinstance(i, slice) else 1
        return self.items[i]
""")

P("combination-sum", "combinations(numbers, target)", """
Find every group of numbers that adds up to the target. The numbers are different and positive, and each can be used as often as you like. Return each group once, in any order.
[2, 3, 6, 7] and 7 -> [[2, 2, 3], [7]]
""", """
example: groups(combinations([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]
several: groups(combinations([2, 3, 5], 8)) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
impossible: groups(combinations([2], 1)) == []
same_one_again: groups(combinations([1], 3)) == [[1, 1, 1]]
not_in_order: groups(combinations([5, 2, 3], 5)) == [[2, 3], [5]]
small_one_comes_last: groups(combinations([3, 5, 2], 5)) == [[2, 3], [5]]
""", """
found = []
def go(i, left, chosen):
    if left == 0: found.append(chosen); return
    if i == len(numbers) or left < 0: return
    go(i, left - numbers[i], chosen + [numbers[i]]); go(i + 1, left, chosen)
go(0, target, [])
return found
""", helpers="""
def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)
""")

P("permutations", "permutations(numbers)", """
Return every possible order of the numbers, which are all different. The orders can come in any sequence.
[1, 2, 3] -> [1, 2, 3], [1, 3, 2], [2, 1, 3] and three more
""", """
example: sorted(permutations([1, 2, 3])) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
two_numbers: sorted(permutations([0, 1])) == [[0, 1], [1, 0]]
one_number: sorted(permutations([1])) == [[1]]
six_numbers:
  found = list(permutations([1, 2, 3, 4, 5, 6]))
  assert len(found) == 720
  assert len({tuple(order) for order in found}) == 720, "some orders are there twice"
""", """
if not numbers: return [[]]
return [[n] + rest for i, n in enumerate(numbers) for rest in permutations(numbers[:i] + numbers[i + 1:])]
""")
