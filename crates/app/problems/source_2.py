# Problems 39 to 75 of Grind 75. See build.py for the format.
from build import P

P("merge-intervals", "merge(intervals)", """
Each interval is [start, end], in no particular order. Join all that overlap or touch, and return what's left, ordered by start.
[[1, 3], [2, 6], [8, 10]] -> [[1, 6], [8, 10]]
""", """
example: merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
touching: merge([[1, 4], [4, 5]]) == [[1, 5]]
one_inside_another: merge([[1, 9], [2, 3]]) == [[1, 9]]
not_in_order: merge([[6, 8], [1, 2], [7, 9]]) == [[1, 2], [6, 9]]
one_interval: merge([[3, 3]]) == [[3, 3]]
chain: merge([[1, 3], [5, 7], [2, 5]]) == [[1, 7]]
two_inside_a_big_one: merge([[1, 9], [2, 3], [4, 5]]) == [[1, 9]]
big_one_comes_last: merge([[2, 3], [4, 5], [1, 9]]) == [[1, 9]]
next_to_each_other: merge([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]
""", """
answer = []
for a, b in sorted(intervals):
    if answer and a <= answer[-1][1]: answer[-1][1] = max(answer[-1][1], b)
    else: answer.append([a, b])
return answer
""")

P("lowest-common-ancestor-of-a-binary-tree", "common_ancestor(root, p, q)", """
p and q are two nodes of the tree. Return the lowest node that has both of them below it. A node counts as being below itself. The values are all different, but in no particular order.
""", """
example:
  root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
  assert common_ancestor(root, find(root, 5), find(root, 1)) is root
one_is_the_answer:
  root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
  assert common_ancestor(root, find(root, 5), find(root, 4)) is find(root, 5)
deeper_down:
  root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
  assert common_ancestor(root, find(root, 7), find(root, 4)) is find(root, 2)
two_nodes:
  root = tree(1, 2)
  assert common_ancestor(root, root, find(root, 2)) is root
different_depths:
  root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
  assert common_ancestor(root, find(root, 6), find(root, 4)) is find(root, 5)
with_a_zero:
  root = tree(3, 5, 1, 6, 2, 0, 8, None, None, 7, 4)
  assert common_ancestor(root, find(root, 0), find(root, 8)) is find(root, 1)
""", """
if not root or root is p or root is q: return root
a, b = common_ancestor(root.left, p, q), common_ancestor(root.right, p, q)
return root if a and b else a or b
""", uses="tree")

P("time-based-key-value-store", "class TimeMap", """
Build a store that remembers old values. set saves a value with a time. get returns the value that was set at that time, or the latest one before it, or "" if there's none. For each key, the times you're given in set only go up. get must be quick, however many values there are.
""", """
example:
  store = TimeMap()
  store.set("colour", "red", 1)
  assert store.get("colour", 1) == "red"
  assert store.get("colour", 3) == "red"
  store.set("colour", "blue", 4)
  assert store.get("colour", 4) == "blue"
  assert store.get("colour", 3) == "red"
too_early:
  store = TimeMap()
  store.set("a", "x", 10)
  assert store.get("a", 9) == ""
unknown_key: TimeMap().get("a", 1) == ""
separate_keys:
  store = TimeMap()
  store.set("a", "x", 1)
  store.set("b", "y", 2)
  assert [store.get("a", 5), store.get("b", 1), store.get("b", 5)] == ["x", "", "y"]
quick:
  store = TimeMap()
  for time in range(1, 80_001):
      store.set("a", str(time), time * 2)
  for time in range(1, 80_001):
      assert store.get("a", time * 2 + 1) == str(time)
time_zero:
  store = TimeMap()
  store.set("a", "x", 0)
  assert store.get("a", 0) == "x"
any_letters:
  store = TimeMap()
  store.set("a", "é", 1)
  assert store.get("a", 1) == "é"
""", """
from bisect import bisect_right

class TimeMap:
    def __init__(self): self.times, self.values = {}, {}
    def set(self, key, value, time):
        self.times.setdefault(key, []).append(time); self.values.setdefault(key, []).append(value)
    def get(self, key, time):
        i = bisect_right(self.times.get(key, []), time)
        return self.values[key][i - 1] if i else ""
""", slow="""
class TimeMap:
    def __init__(self): self.items = {}
    def set(self, key, value, time): self.items.setdefault(key, []).append((time, value))
    def get(self, key, time):
        found = ""
        for t, v in self.items.get(key, []):
            if t <= time: found = v
        return found
""", starter="""
class TimeMap:
    def __init__(self):
        pass

    def set(self, key, value, time):
        pass

    def get(self, key, time):
        pass
""")

P("minimum-window-substring", "smallest_window(text, letters)", """
Find the shortest unbroken piece of the text that contains all the letters. If a letter is asked for twice, it must be there twice. Return that piece, or "" if there isn't one. There's never a tie. It must be quick for long texts too.
"ADOBECODEBANC" and "ABC" -> "BANC"
""", """
example: smallest_window("ADOBECODEBANC", "ABC") == "BANC"
all_of_it: smallest_window("a", "a") == "a"
not_enough: smallest_window("a", "aa") == ""
twice: smallest_window("abcdba", "aab") == "abcdba"
at_the_start: smallest_window("cabxxxxabyyc", "abc") == "cab"
long_text: smallest_window("a" * 40_000 + "b" + "c" * 40_000, "abc") == "abc"
""", """
need = {}
for c in letters: need[c] = need.get(c, 0) + 1
missing, start, best = len(letters), 0, ""
for end, c in enumerate(text):
    if need.get(c, 0) > 0: missing -= 1
    need[c] = need.get(c, 0) - 1
    while not missing:
        if not best or end - start + 1 < len(best): best = text[start:end + 1]
        need[text[start]] += 1
        if need[text[start]] > 0: missing += 1
        start += 1
return best
""", slow="""
from collections import Counter
need, best = Counter(letters), ""
for i in range(len(text)):
    have = Counter()
    for j in range(i, len(text)):
        have[text[j]] += 1
        if all(have[c] >= n for c, n in need.items()):
            if not best or j - i + 1 < len(best): best = text[i:j + 1]
            break
return best
""")

P("serialize-and-deserialize-binary-tree", "", """
Turn a tree into text, and turn that text back into the same tree. How the text looks is up to you. An empty tree is None. The values are whole numbers.
""", """
example: round_trip(1, 2, 3, None, None, 4, 5)
empty: round_trip()
one_node: round_trip(7)
negative_and_long: round_trip(-10, 200, -3000)
one_side: round_trip(1, 2, None, 3, None, 4)
equal_values: round_trip(1, 1, 1, None, 1)
zero_and_minus_one: round_trip(0, -1, 0)
text_is_enough:
  # One program makes the text and another one reads it, so nothing else that you keep is there.
  import ast, subprocess, sys
  def alone(code):
      code = f"import sys; sys.path[:0] = {sys.path!r}; import serialize_and_deserialize_binary_tree as yours; {code}"
      ran = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", errors="replace")
      assert ran.returncode == 0, ran.stderr
      return ast.literal_eval(ran.stdout.splitlines()[-1])
  text = alone("Node = yours.TreeNode; print(ascii(yours.serialize(Node(123_456, Node(-234_567, Node(345_678))))))")
  found = alone(f"root = yours.deserialize({text!a}); left = root.left; print([root.val, left.val, left.left.val, root.right, left.right])")
  assert found == [123_456, -234_567, 345_678, None, None]
""", """
def serialize(root):
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}" if root else "#"

def deserialize(text):
    items = iter(text.split(","))
    def build():
        x = next(items)
        if x == "#": return None
        node = TreeNode(int(x)); node.left = build(); node.right = build()
        return node
    return build()
""", uses="tree", starter="""
def serialize(root):
    # Return text.
    pass


def deserialize(text):
    # Return the root of the tree.
    pass
""", helpers="""
def round_trip(*items):
    text, other = serialize(tree(*items)), serialize(tree(3, None, 5))
    assert isinstance(text, str), "serialize should return text"
    assert level_order(deserialize(text)) == list(items)
    assert level_order(deserialize(other)) == [3, None, 5]
    # The same text again gives the same tree.
    assert level_order(deserialize(text)) == list(items)
""", wrong=["""
def serialize(root):
    global kept
    kept = root
    return ""

def deserialize(text):
    return kept
""", """
kept = {}

def serialize(root):
    kept[str(id(root))] = root
    return str(id(root))

def deserialize(text):
    return kept[text]
""", """
import sys, types
codec = sys.modules.setdefault("codec", types.SimpleNamespace(kept={}))

def serialize(root):
    codec.kept[str(id(root))] = root
    return str(id(root))

def deserialize(text):
    return codec.kept[text]
""", """
numbers = []

def serialize(root):
    if not root: return "#"
    if root.val not in numbers: numbers.append(root.val)
    return f"{numbers.index(root.val)},{serialize(root.left)},{serialize(root.right)}"

def deserialize(text):
    items = iter(text.split(","))
    def build():
        x = next(items)
        if x == "#": return None
        node = TreeNode(numbers[int(x)]); node.left = build(); node.right = build()
        return node
    return build()
"""])

P("trapping-rain-water", "water(heights)", """
Each number is the height of a wall that's 1 wide. After it rains, water stays wherever there's something higher on both sides. Return how much stays in total. It must be quick for long lists too.
[3, 0, 2] -> 2
""", """
example: water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
one_big_gap: water([4, 2, 0, 3, 2, 5]) == 9
only_up: water([1, 2, 3]) == 0
nothing_there: water([]) == 0
flat: water([2, 2, 2]) == 0
long_wall: water([60_000] + [0] * 59_998 + [1]) == 59_998
two_equal_walls: water([3, 3, 1, 5]) == 2
""", """
low, high, a, b, total = 0, len(heights) - 1, 0, 0, 0
while low < high:
    if heights[low] < heights[high]: a = max(a, heights[low]); total += a - heights[low]; low += 1
    else: b = max(b, heights[high]); total += b - heights[high]; high -= 1
return total
""", slow="""
total = 0
for i in range(len(heights)):
    left = right = 0
    for h in heights[:i + 1]: left = max(left, h)
    for h in heights[i:]: right = max(right, h)
    total += min(left, right) - heights[i]
return total
""")

P("find-median-from-data-stream", "class MedianFinder", """
Numbers arrive one at a time. At any moment, find_median must return the middle one of all so far when they're put in order. With an even count, it's the average of the two in the middle. It must stay quick when there are many numbers.
""", """
example:
  finder = MedianFinder()
  finder.add(1)
  finder.add(2)
  assert finder.find_median() == 1.5
  finder.add(3)
  assert finder.find_median() == 2
not_in_order:
  finder = MedianFinder()
  found = []
  for n in [5, 15, 1, 3]:
      finder.add(n)
      found.append(finder.find_median())
  assert found == [5, 10, 5, 4]
equal_numbers:
  finder = MedianFinder()
  for n in [2, 2, 2, 2]:
      finder.add(n)
  assert finder.find_median() == 2
negative_numbers:
  finder = MedianFinder()
  for n in [-1, -2, -3]:
      finder.add(n)
  assert finder.find_median() == -2
quick:
  finder = MedianFinder()
  for n in range(50_000):
      finder.add(n * 7919 % 50_000)
      finder.find_median()
  assert finder.find_median() == 24_999.5
without_asking_in_between:
  finder = MedianFinder()
  for n in [5, 3, 0]:
      finder.add(n)
  assert finder.find_median() == 3
""", """
from heapq import heappush, heappop

class MedianFinder:
    def __init__(self): self.low, self.high = [], []
    def add(self, n):
        heappush(self.low, -n); heappush(self.high, -heappop(self.low))
        if len(self.high) > len(self.low): heappush(self.low, -heappop(self.high))
    def find_median(self):
        return -self.low[0] if len(self.low) > len(self.high) else (self.high[0] - self.low[0]) / 2
""", slow="""
class MedianFinder:
    def __init__(self): self.items = []
    def add(self, n): self.items.append(n)
    def find_median(self):
        items = sorted(self.items, key=lambda n: n); m = len(items) // 2
        return items[m] if len(items) % 2 else (items[m - 1] + items[m]) / 2
""", starter="""
class MedianFinder:
    def __init__(self):
        pass

    def add(self, number):
        pass

    def find_median(self):
        pass
""")

P("majority-element", "majority(numbers)", """
One number appears more often than all the others put together. Return it.
[3, 2, 3] -> 3
""", """
example: majority([2, 2, 1, 1, 1, 2, 2]) == 2
three: majority([3, 2, 3]) == 3
one_number: majority([9]) == 9
not_at_the_start: majority([1, 1, 5, 5, 5]) == 5
negative: majority([-1, 4, -1]) == -1
not_at_the_end: majority([1, 1, 2]) == 1
spread_out: majority([6, 5, 6, 4, 6, 6, 5]) == 6
zero_counts: majority([0, 0, 1]) == 0
""", """
return sorted(numbers)[len(numbers) // 2]
""")

P("add-binary", "add_binary(first, second)", """
Both texts are numbers written with only 0 and 1. Return their sum, written the same way. Try it without turning them into ordinary numbers.
"11" and "1" -> "100", because 3 + 1 = 4
""", """
example: add_binary("11", "1") == "100"
carrying: add_binary("1010", "1011") == "10101"
zeros: add_binary("0", "0") == "0"
different_lengths: add_binary("1", "11111") == "100000"
long_numbers: add_binary("1" * 300, "1") == "1" + "0" * 300
one_and_one_and_one: add_binary("11", "11") == "110"
one_is_much_longer:
  assert add_binary("1010", "1") == "1011"
  assert add_binary("1", "1010") == "1011"
""", """
return bin(int(first, 2) + int(second, 2))[2:]
""")

P("diameter-of-binary-tree", "diameter(root)", """
Find the longest path between any two nodes of the tree, and return how many steps it has. It doesn't need to go through the root.
""", """
example: diameter(tree(1, 2, 3, 4, 5)) == 3
two_nodes: diameter(tree(1, 2)) == 1
one_node: diameter(tree(1)) == 0
not_through_the_root: diameter(tree(1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8)) == 6
in_a_row: diameter(tree(1, 2, None, 3, None, 4)) == 3
deep_on_the_right: diameter(tree(1, None, 2, None, 3, 4, 5, 6, None, None, 7, 8, None, None, 9)) == 6
""", """
best = 0
def height(node):
    nonlocal best
    if not node: return 0
    a, b = height(node.left), height(node.right)
    best = max(best, a + b)
    return max(a, b) + 1
height(root)
return best
""", uses="tree")

P("middle-of-the-linked-list", "middle(head)", """
Return the node in the middle of the linked list. If there are two, return the second one.
1 -> 2 -> 3 -> 4 gives the node with 3
""", """
example: values(middle(linked(1, 2, 3, 4, 5))) == [3, 4, 5]
even_length: values(middle(linked(1, 2, 3, 4, 5, 6))) == [4, 5, 6]
one_node: values(middle(linked(1))) == [1]
two_nodes: values(middle(linked(1, 2))) == [2]
the_node_itself:
  head = linked(1, 2, 3)
  assert middle(head) is head.next
""", """
slow = fast = head
while fast and fast.next: slow, fast = slow.next, fast.next.next
return slow
""", uses="list")

P("accounts-merge", "merge_accounts(accounts)", """
Each account is a list: a name, and then email addresses. Two accounts belong to the same person if they share an address, also by way of other accounts. The same name alone isn't enough. Return one account per person: the name, then all their addresses in alphabetical order. The people can be in any order.
""", """
example:
  accounts = [["John", "john1@x", "john2@x"], ["John", "john1@x", "john3@x"], ["Mary", "mary@x"], ["John", "other@x"]]
  assert plain(sorted(merge_accounts(accounts))) == [["John", "john1@x", "john2@x", "john3@x"], ["John", "other@x"], ["Mary", "mary@x"]]
nothing_shared: sorted(merge_accounts([["A", "a@x"], ["B", "b@x"]])) == [["A", "a@x"], ["B", "b@x"]]
by_way_of_another: sorted(merge_accounts([["A", "1@x", "2@x"], ["A", "3@x", "4@x"], ["A", "2@x", "3@x"]])) == [["A", "1@x", "2@x", "3@x", "4@x"]]
same_address_twice: sorted(merge_accounts([["A", "b@x", "a@x", "b@x"]])) == [["A", "a@x", "b@x"]]
one_joins_several: merge_accounts([["A", "1@x", "5@x"], ["A", "2@x"], ["A", "3@x"], ["A", "1@x", "2@x", "3@x"], ["A", "4@x", "5@x"]]) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]
""", """
groups = []
for name, *emails in accounts:
    emails = set(emails); rest = []
    for n, e in groups:
        if e & emails: emails |= e
        else: rest.append((n, e))
    groups = rest + [(name, emails)]
return [[n] + sorted(e) for n, e in groups]
""")

P("sort-colors", "sort_colors(colors)", """
The list contains only 0, 1 and 2. Put it in order by changing the list itself, without returning anything. Don't use sort or sorted. Can you do it in one pass?
[2, 0, 1] becomes [0, 1, 2]
""", """
example: after([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
one_of_each: after([2, 0, 1]) == [0, 1, 2]
backwards: after([2, 2, 1, 1, 0, 0]) == [0, 0, 1, 1, 2, 2]
two_colors: after([2, 0]) == [0, 2]
one_missing: after([1, 0, 1, 0]) == [0, 0, 1, 1]
swapped_one_counts_too: after([1, 2, 0]) == [0, 1, 2]
""", """
low, i, high = 0, 0, len(colors) - 1
while i <= high:
    if colors[i] == 0: colors[low], colors[i] = colors[i], colors[low]; low += 1; i += 1
    elif colors[i] == 2: colors[high], colors[i] = colors[i], colors[high]; high -= 1
    else: i += 1
""", helpers="""
def after(colors):
    sort_colors(colors)
    return colors
""")

P("word-break", "can_split(text, words)", """
Return True if the text can be cut into pieces that are all in the list of words. A word can be used more than once. Working out the same thing again and again is too slow.
"applepenapple" with ["apple", "pen"] -> True
""", """
example: can_split("applepenapple", ["apple", "pen"]) == True
two_words: can_split("leetcode", ["leet", "code"]) == True
something_left_over: can_split("catsandog", ["cats", "dog", "sand", "and", "cat"]) == False
longest_first_is_wrong: can_split("aaaaaa", ["aaaa", "aaa"]) == True
first_choice_is_wrong: can_split("abcd", ["a", "abc", "b", "cd"]) == True
not_quite: can_split("ab", ["a"]) == False
long_text: can_split("a" * 150 + "b", ["a", "aa", "aaa", "aaaa"]) == False
the_shortest_isnt_best: can_split("abcd", ["a", "abc", "d"]) == True
rest_doesnt_join_up: can_split("aabb", ["ab"]) == False
""", """
ok = [True] + [False] * len(text)
for i in range(1, len(text) + 1):
    ok[i] = any(ok[i - len(w)] and text[i - len(w):i] == w for w in words if len(w) <= i)
return ok[-1]
""", slow="""
return not text or any(text.startswith(w) and can_split(text[len(w):], words) for w in words)
""")

P("partition-equal-subset-sum", "can_partition(numbers)", """
Return True if the numbers can be divided into two groups with the same sum. Every number must be in one of them. They're all positive. Working out the same thing again and again is too slow.
[1, 5, 11, 5] -> True: 11 and 1 + 5 + 5
""", """
example: can_partition([1, 5, 11, 5]) == True
impossible: can_partition([1, 2, 3, 5]) == False
two_equal: can_partition([4, 4]) == True
one_number: can_partition([2]) == False
even_but_impossible: can_partition([1, 1, 4]) == False
biggest_first_is_wrong: can_partition([2, 2, 2, 2, 3, 3]) == True
many_numbers: can_partition([100] * 99 + [98]) == False
not_by_the_biggest_first: can_partition([3, 3, 2, 2, 2]) == True
several_small_ones: can_partition([5, 4, 3, 2, 2, 2, 2]) == True
""", """
half, odd = divmod(sum(numbers), 2)
if odd: return False
sums = {0}
for n in numbers: sums |= {s + n for s in sums if s + n <= half}
return half in sums
""", slow="""
def go(i, a, b):
    if i == len(numbers): return a == b
    return go(i + 1, a + numbers[i], b) or go(i + 1, a, b + numbers[i])
return go(0, 0, 0)
""")

P("string-to-integer-atoi", "to_integer(text)", """
Read a whole number from the start of the text, without using int(). Skip spaces first. Then there may be one + or -. Then read digits until something else comes. Return 0 if there are none. A result below -2147483648 or above 2147483647 becomes that limit.
"  -042abc" -> -42
""", """
example: to_integer("   -042") == -42
plain: to_integer("42") == 42
text_after_it: to_integer("1337c0d3") == 1337
text_before_it: to_integer("words and 987") == 0
two_signs: to_integer("+-12") == 0
too_big: to_integer("99999999999") == 2147483647
too_small: to_integer("-91283472332") == -2147483648
empty: to_integer("") == 0
plus: to_integer("+7") == 7
sign_then_space: to_integer("- 5") == 0
only_spaces: to_integer("   ") == 0
only_a_sign: to_integer("-") == 0
minus_and_then_plus: to_integer("-+12") == 0
zero_and_then_something:
  assert to_integer("0-1") == 0
  assert to_integer("0 5") == 0
just_too_big: to_integer("2147483648") == 2147483647
many_zeros_first: to_integer("00000000012") == 12
""", """
import re
found = re.match(r" *([+-]?[0-9]+)", text)
return max(-2**31, min(2**31 - 1, int(found[1]))) if found else 0
""")

P("spiral-matrix", "spiral(grid)", """
Read the grid in a spiral, starting at the top left: along the top, down the right side, back along the bottom, up the left side, and so on inwards. Return the values in that order.
[[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
""", """
example: spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
wide: spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
one_row: spiral([[1, 2, 3]]) == [1, 2, 3]
one_column: spiral([[1], [2], [3]]) == [1, 2, 3]
tall: spiral([[1, 2], [3, 4], [5, 6]]) == [1, 2, 4, 6, 5, 3]
one_cell: spiral([[7]]) == [7]
equal_numbers: spiral([[0, 0, 1], [1, 0, 0]]) == [0, 0, 1, 0, 0, 1]
four_by_four: spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]) == [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
""", """
answer, grid = [], [list(r) for r in grid]
while grid:
    answer += grid.pop(0)
    grid = [list(r) for r in zip(*grid)][::-1]
return answer
""")

P("subsets", "subsets(numbers)", """
Return every group you can make by leaving out any of the numbers, including the empty group and all of them. The numbers are all different. Any order is fine.
[1, 2] -> [], [1], [2], [1, 2]
""", """
example: groups(subsets([1, 2, 3])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
one_number: groups(subsets([0])) == [[], [0]]
two_numbers: groups(subsets([5, 4])) == [[], [4], [4, 5], [5]]
ten_numbers:
  found = groups(subsets(list(range(10))))
  assert len(found) == 1024
  assert len({tuple(group) for group in found}) == 1024, "some groups are there twice"
""", """
answer = [[]]
for n in numbers: answer += [g + [n] for g in answer]
return answer
""", helpers="""
def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)
""")

P("binary-tree-right-side-view", "right_view(root)", """
Imagine standing to the right of the tree. Return the values you'd see from top to bottom: the last node of every level.
""", """
example: right_view(tree(1, 2, 3, None, 5, None, 4)) == [1, 3, 4]
left_is_deeper: right_view(tree(1, 2, 3, 4)) == [1, 3, 4]
only_right: right_view(tree(1, None, 3)) == [1, 3]
empty: right_view(None) == []
only_left: right_view(tree(1, 2, None, 3)) == [1, 2, 3]
deepest_is_on_the_left: right_view(tree(1, 2, 0, 4, 5, None, None, 6)) == [1, 0, 5, 6]
""", """
answer, now = [], [root] if root else []
while now:
    answer.append(now[-1].val)
    now = [c for n in now for c in (n.left, n.right) if c]
return answer
""", uses="tree")

P("longest-palindromic-substring", "longest_palindrome(text)", """
Find the longest unbroken piece of the text that reads the same in both directions. If several are equally long, any of them is fine.
"babad" -> "bab" or "aba"
""", """
example: longest_palindrome("babad") in ("bab", "aba")
even_length: longest_palindrome("cbbd") == "bb"
one_letter: longest_palindrome("a") == "a"
all_of_it: longest_palindrome("racecar") == "racecar"
in_the_middle: longest_palindrome("xyzabccbaq") == "abccba"
long_text: longest_palindrome("ab" * 400 + "c" + "ba" * 400) == "ab" * 400 + "c" + "ba" * 400
long_without_one: len(longest_palindrome("abc" * 700)) == 1
not_just_there_backwards: longest_palindrome("aacabdkacaa") == "aca"
at_the_start: longest_palindrome("aab") == "aa"
""", """
best = ""
for i in range(len(text)):
    for a, b in ((i, i), (i, i + 1)):
        while a >= 0 and b < len(text) and text[a] == text[b]: a -= 1; b += 1
        if b - a - 1 > len(best): best = text[a + 1:b]
return best
""")

P("word-ladder", "ladder(begin, end, words)", """
Get from the first word to the last by changing one letter at a time. Every word on the way, and the last one, must be in the list. Return how many words the shortest route has, counting both ends, or 0 if there isn't one.
"hit" to "cog" with ["hot", "dot", "dog", "lot", "log", "cog"] -> 5: hit, hot, dot, dog, cog
""", """
example: ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
end_not_in_the_list: ladder("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
one_change: ladder("a", "c", ["a", "b", "c"]) == 2
no_route: ladder("abc", "xyz", ["abd", "xyz"]) == 0
shortest_not_first: ladder("aa", "bb", ["ac", "cc", "cb", "ab", "bb"]) == 3
places_matter: ladder("ab", "ca", ["ca"]) == 0
a_step_away_first: ladder("bca", "bbc", ["aca", "acb", "bcb", "acc", "abc", "bbc"]) == 5
""", """
left, now, count = set(words), {begin}, 1
while now:
    if end in now: return count
    left -= now
    now = {w for w in left for x in now if sum(a != b for a, b in zip(w, x)) == 1}; count += 1
return 0
""")

P("basic-calculator", "calculate(text)", """
Work out a sum written as text. It can contain whole numbers, +, -, brackets and spaces. A - can also be in front of a number or a bracket. Don't use eval. It never comes right after another + or -.
"(1+(4+5+2)-3)+(6+8)" -> 23
""", """
example: calculate("(1+(4+5+2)-3)+(6+8)") == 23
spaces: calculate(" 2-1 + 2 ") == 3
minus_a_bracket: calculate("5-(2+3)") == 0
starts_with_minus: calculate("-(3-1)") == -2
long_numbers: calculate("1000 - 999") == 1
nested_minus: calculate("10-(5-(4-1))") == 8
only_a_number: calculate("42") == 42
plus_after_a_minus_bracket: calculate("9-(1+2)+4") == 10
several_minuses: calculate("-5+2-(1-(-4))+7") == -1
""", """
total, sign, number, stack = 0, 1, 0, []
for c in text + "+":
    if c.isdigit(): number = number * 10 + int(c)
    elif c in "+-": total += sign * number; number = 0; sign = 1 if c == "+" else -1
    elif c == "(": stack.append((total, sign)); total, sign = 0, 1
    elif c == ")":
        total += sign * number; number = 0
        before, s = stack.pop(); total = before + s * total
return total
""")

P("maximum-profit-in-job-scheduling", "best_profit(starts, ends, profits)", """
Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job at a time, but one can start at the moment another ends. Return the most you can earn. Working out the same thing again and again is too slow.
""", """
example: best_profit([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120
several_jobs: best_profit([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150
all_overlap: best_profit([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6
not_in_order: best_profit([5, 1], [6, 2], [3, 4]) == 7
one_job: best_profit([1], [2], [9]) == 9
many_jobs: best_profit(list(range(400)), [start + 2 for start in range(400)], [1] * 400) == 200
an_early_big_one: best_profit([1, 1, 5], [2, 4, 6], [9, 1, 5]) == 14
""", """
from bisect import bisect_right
best_ends, best = [0], [0]
for end, start, profit in sorted(zip(ends, starts, profits)):
    total = best[bisect_right(best_ends, start) - 1] + profit
    if total > best[-1]: best_ends.append(end); best.append(total)
return best[-1]
""", slow="""
jobs = sorted(zip(starts, ends, profits))
def go(i, free):
    if i == len(jobs): return 0
    skip = go(i + 1, free)
    s, e, p = jobs[i]
    return max(skip, go(i + 1, e) + p) if s >= free else skip
return go(0, 0)
""")

P("merge-k-sorted-lists", "merge_all(lists)", """
You get a list of linked lists, each of them in order. Join them all into one linked list that's in order, and return its first node, or None if there's nothing in them. Some of them can be empty (None).
""", """
example: values(merge_all([linked(1, 4, 5), linked(1, 3, 4), linked(2, 6)])) == [1, 1, 2, 3, 4, 4, 5, 6]
one_list: values(merge_all([linked(7, 8)])) == [7, 8]
nothing_in_them:
  assert values(merge_all([None, linked(3)])) == [3]
  assert values(merge_all([None])) == []
  assert values(merge_all([])) == []
some_are_empty: values(merge_all([None, linked(2), None, linked(1)])) == [1, 2]
many_lists: values(merge_all([linked(i, i + 250) for i in range(250)])) == list(range(500))
negative_numbers: values(merge_all([linked(-3, 0), linked(-5, 2)])) == [-5, -3, 0, 2]
""", """
items = []
for node in lists:
    while node: items.append(node); node = node.next
items.sort(key=lambda n: n.val)
for a, b in zip(items, items[1:] + [None]): a.next = b
return items[0] if items else None
""", uses="list")

P("largest-rectangle-in-histogram", "largest(heights)", """
The numbers are the heights of bars next to each other, each 1 wide. Find the biggest rectangle that fits inside them, and return its area. It must be quick for long lists too.
[2, 1, 5, 6, 2, 3] -> 10, using 5 and 6 up to height 5
""", """
example: largest([2, 1, 5, 6, 2, 3]) == 10
two_bars: largest([2, 4]) == 4
low_but_wide: largest([1, 1, 1, 1, 3]) == 5
one_bar: largest([7]) == 7
with_a_gap: largest([5, 0, 5]) == 5
rising: largest([1, 2, 3, 4, 5]) == 9
long_row: largest(list(range(1, 40_001))) == 400_020_000
low_in_the_middle: largest([2, 1, 2]) == 3
""", """
best, stack = 0, []
for i, h in enumerate(heights + [0]):
    start = i
    while stack and stack[-1][1] >= h:
        start, height = stack.pop(); best = max(best, height * (i - start))
    stack.append((start, h))
return best
""", slow="""
best = 0
for i in range(len(heights)):
    low = heights[i]
    for j in range(i, len(heights)):
        low = min(low, heights[j]); best = max(best, low * (j - i + 1))
return best
""")

P("maximum-depth-of-binary-tree", "depth(root)", """
Return how many levels the tree has. An empty tree has 0.
""", """
example: depth(tree(3, 9, 20, None, None, 15, 7)) == 3
one_side: depth(tree(1, None, 2)) == 2
empty: depth(None) == 0
one_node: depth(tree(1)) == 1
left_is_deeper: depth(tree(1, 2, 3, 4, None, None, None, 5)) == 4
with_a_bend: depth(tree(1, 2, None, None, 3)) == 3
zeros_count: depth(tree(0, 0)) == 2
""", """
return max(depth(root.left), depth(root.right)) + 1 if root else 0
""", uses="tree")

P("contains-duplicate", "has_duplicate(numbers)", """
Return True if any number is in the list more than once. It must be quick for long lists too.
[1, 2, 3, 1] -> True
""", """
example: has_duplicate([1, 2, 3, 1]) == True
all_different: has_duplicate([1, 2, 3, 4]) == False
several: has_duplicate([1, 1, 1, 3, 3]) == True
not_the_first: has_duplicate([1, 2, 2]) == True
apart: has_duplicate([1, 2, 3, 4, 2]) == True
one_number: has_duplicate([5]) == False
long_list: has_duplicate(list(range(150_000))) == False
negative_isnt_the_last: has_duplicate([-1, 0, 1]) == False
""", """
return len(set(numbers)) < len(numbers)
""", slow="""
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]: return True
return False
""")

P("unique-paths", "paths(rows, columns)", """
A robot is in the top left corner of a grid and can only move right or down. Return how many different ways there are to the bottom right corner. Working out the same thing again and again is too slow.
2 rows and 3 columns -> 3
""", """
example: paths(3, 7) == 28
small: paths(2, 3) == 3
one_row: paths(1, 9) == 1
one_cell: paths(1, 1) == 1
square: paths(3, 3) == 6
big_grid: paths(18, 18) == 2_333_606_220
taller_than_wide: paths(7, 3) == 28
very_big: paths(35, 35) == 28453041475240576740
""", """
row = [1] * columns
for _ in range(rows - 1):
    for i in range(1, columns): row[i] += row[i - 1]
return row[-1]
""", slow="""
return 1 if rows == 1 or columns == 1 else paths(rows - 1, columns) + paths(rows, columns - 1)
""")

P("construct-binary-tree-from-preorder-and-inorder-traversal", "build(preorder, inorder)", """
Both lists have the values of the same tree, which are all different. preorder lists each node, then its left side, then its right side. inorder lists each node's left side, then the node, then its right side. Rebuild the tree and return its root.
""", """
example: level_order(build([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
one_node: level_order(build([-1], [-1])) == [-1]
only_left: level_order(build([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3]
only_right: level_order(build([1, 2, 3], [1, 2, 3])) == [1, None, 2, None, 3]
seven_nodes: level_order(build([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7])) == [1, 2, 3, 4, 5, 6, 7]
""", """
if not preorder: return None
i = inorder.index(preorder[0])
return TreeNode(preorder[0], build(preorder[1:i + 1], inorder[:i]), build(preorder[i + 1:], inorder[i + 1:]))
""", uses="tree")

P("container-with-most-water", "most_water(heights)", """
The numbers are the heights of thin walls, one step apart. Choose two walls to hold water between them. The water is as high as the lower wall and as wide as the distance between them. Return the most they can hold. It must be quick for long lists too.
[1, 8, 6, 2, 5, 4, 8, 3, 7] -> 49: height 7, width 7
""", """
example: most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
two_walls: most_water([1, 1]) == 1
not_the_highest: most_water([1, 2, 4, 3]) == 4
far_apart: most_water([4, 3, 2, 1, 4]) == 16
long_row: most_water([1] * 60_000) == 59_999
both_walls_inside: most_water([1, 9, 8, 1]) == 8
""", """
low, high, best = 0, len(heights) - 1, 0
while low < high:
    best = max(best, (high - low) * min(heights[low], heights[high]))
    if heights[low] < heights[high]: low += 1
    else: high -= 1
return best
""", slow="""
best = 0
for i in range(len(heights)):
    for j in range(i + 1, len(heights)):
        best = max(best, (j - i) * min(heights[i], heights[j]))
return best
""")

P("letter-combinations-of-a-phone-number", "combinations(digits)", """
On an old phone, each digit stands for letters: 2 abc, 3 def, 4 ghi, 5 jkl, 6 mno, 7 pqrs, 8 tuv, 9 wxyz. Return every text that the digits could stand for, in any order. No digits give an empty list.
"23" -> "ad", "ae", "af", "bd" and five more
""", """
example: sorted(combinations("23")) == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
none: combinations("") == []
one_digit: sorted(combinations("2")) == ["a", "b", "c"]
four_letters: sorted(combinations("9")) == ["w", "x", "y", "z"]
longer: len(set(combinations("7979"))) == 256
every_key: sorted("".join(sorted(combinations(d))) for d in "2345678") == ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv"]
each_only_once: sorted(combinations("797")) == sorted(a + b + c for a in "pqrs" for b in "wxyz" for c in "pqrs")
""", """
keys = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
answer = [""] if digits else []
for d in digits: answer = [a + c for a in answer for c in keys[d]]
return answer
""")

P("word-search", "exists(board, word)", """
Return True if you can find the word in the grid by moving from letter to letter: up, down, left or right. A cell can only be used once.
""", """
example: exists(["ABCE", "SFCS", "ADEE"], "ABCCED") == True
turning: exists(["ABCE", "SFCS", "ADEE"], "SEE") == True
cell_only_once: exists(["ABCE", "SFCS", "ADEE"], "ABCB") == False
one_letter: exists(["A"], "A") == True
not_there: exists(["AB", "CD"], "AD") == False
the_long_way_round: exists(["AAB", "CAA"], "CAAAAB") == True
one_too_many: exists(["AAB", "CAA"], "CAAAAAB") == False
not_round_the_edge: exists(["ABC"], "AC") == False
back_after_a_wrong_turn: exists(["BAB", "ABB", "AAA"], "AABAABBA") == True
no_cell_twice: exists(["AB", "AA"], "AAABA") == False
""", """
def go(r, c, i):
    if i == len(word): return True
    if not (0 <= r < len(board) and 0 <= c < len(board[0]) and board[r][c] == word[i]): return False
    board[r][c] = None
    found = any(go(a, b, i + 1) for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
    board[r][c] = word[i]
    return found
return any(go(r, c, 0) for r in range(len(board)) for c in range(len(board[0])))
""", before="""
# The board is a list of lists, such as [["A", "B"], ["C", "D"]].
""", wrap=("exists([", "exists(cells([", "], ", "]), "), wrap_helper="""
def cells(rows):
    return [list(row) for row in rows]
""")

P("find-all-anagrams-in-a-string", "find_anagrams(text, word)", """
Return every position in the text where a rearrangement of the word starts, from first to last. It must be quick for long texts too.
"cbaebabacd" and "abc" -> [0, 6], for "cba" and "bac"
""", """
example: find_anagrams("cbaebabacd", "abc") == [0, 6]
overlapping: find_anagrams("abab", "ab") == [0, 1, 2]
none: find_anagrams("hello", "xyz") == []
word_is_longer: find_anagrams("a", "ab") == []
repeated_letter: find_anagrams("baa", "aa") == [1]
long_text: find_anagrams("ab" * 30_000, "ab" * 10_000) == list(range(40_001))
how_often_matters: find_anagrams("accbb", "bbc") == [2]
same_length: find_anagrams("ba", "ab") == [0]
""", """
from collections import Counter
need, answer = Counter(word), []
for i, c in enumerate(text):
    need[c] -= 1
    if not need[c]: del need[c]
    if i >= len(word):
        old = text[i - len(word)]; need[old] += 1
        if not need[old]: del need[old]
    if i >= len(word) - 1 and not need: answer.append(i - len(word) + 1)
return answer
""", slow="""
return [i for i in range(len(text) - len(word) + 1) if sorted(text[i:i + len(word)]) == sorted(word)]
""")

P("minimum-height-trees", "best_roots(count, links)", """
Nodes 0 to count - 1 are linked so that there's exactly one route between any two. You can pick up this tree by any node, which becomes the root. Return the nodes that give the lowest height, in any order. There are always one or two. There can be very many nodes, so trying each one as the root is too slow.
4 nodes with [[1, 0], [1, 2], [1, 3]] -> [1]
""", """
example: sorted(best_roots(4, [[1, 0], [1, 2], [1, 3]])) == [1]
two_roots: sorted(best_roots(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]
one_node: sorted(best_roots(1, [])) == [0]
two_nodes: sorted(best_roots(2, [[0, 1]])) == [0, 1]
in_a_row: sorted(best_roots(5, [[i, i + 1] for i in range(4)])) == [2]
many_nodes: sorted(best_roots(16_383, [[i, (i - 1) // 2] for i in range(1, 16_383)])) == [0]
a_short_side_branch: sorted(best_roots(6, [[0, 3], [1, 2], [2, 3], [3, 4], [4, 5]])) == [3]
""", """
if count == 1: return [0]
near = [set() for _ in range(count)]
for a, b in links: near[a].add(b); near[b].add(a)
leaves, left = [i for i in range(count) if len(near[i]) == 1], count
while left > 2:
    left -= len(leaves); new = []
    for leaf in leaves:
        other = near[leaf].pop(); near[other].remove(leaf)
        if len(near[other]) == 1: new.append(other)
    leaves = new
return leaves
""", slow="""
near = [[] for _ in range(count)]
for a, b in links: near[a].append(b); near[b].append(a)
def height(root):
    seen, now, h = {root}, [root], 0
    while now:
        now = [x for n in now for x in near[n] if x not in seen]; seen.update(now); h += 1
    return h
heights = [height(i) for i in range(count)]
return [i for i in range(count) if heights[i] == min(heights)]
""")

P("task-scheduler", "shortest_time(tasks, wait)", """
Each letter is a kind of task, and each task takes 1 minute. Between two tasks of the same kind there must be at least wait minutes, in which you can do other kinds or nothing. The order is up to you. Return the fewest minutes in which everything can be done.
"AAABBB" with wait 2 -> 8: A B _ A B _ A B
""", """
example: shortest_time("AAABBB", 2) == 8
no_waiting: shortest_time("AAABBB", 0) == 6
no_gaps_needed: shortest_time("AAABBBCCDD", 2) == 10
only_one_kind: shortest_time("AAA", 3) == 9
one_task: shortest_time("A", 5) == 1
one_most_common: shortest_time("AAAAAABCDEFG", 2) == 16
the_order_given_isnt_best: shortest_time("ADBBAD", 1) == 6
""", """
counts = [tasks.count(t) for t in set(tasks)]
return max(len(tasks), (max(counts) - 1) * (wait + 1) + counts.count(max(counts)))
""")

P("lru-cache", "class LRUCache", """
Build a store with limited space. When it's full and a new key is added, the one that hasn't been used for the longest time is removed. Both get and put count as using a key. get returns -1 for a key that isn't there. Both must be quick, however much is stored.
""", """
example:
  cache = LRUCache(2)
  cache.put(1, 1)
  cache.put(2, 2)
  assert cache.get(1) == 1
  cache.put(3, 3)
  assert cache.get(2) == -1
  cache.put(4, 4)
  assert [cache.get(1), cache.get(3), cache.get(4)] == [-1, 3, 4]
new_value:
  cache = LRUCache(2)
  cache.put(1, 1)
  cache.put(2, 2)
  cache.put(1, 10)
  cache.put(3, 3)
  assert [cache.get(1), cache.get(2), cache.get(3)] == [10, -1, 3]
space_for_one:
  cache = LRUCache(1)
  cache.put(1, 1)
  cache.put(2, 2)
  assert [cache.get(1), cache.get(2)] == [-1, 2]
missing: LRUCache(3).get(7) == -1
quick:
  cache = LRUCache(60_000)
  for i in range(60_000):
      cache.put(i, i)
  for i in range(60_000):
      assert cache.get(59_999 - i) == 59_999 - i
new_value_when_full:
  cache = LRUCache(2)
  cache.put(1, 1)
  cache.put(2, 2)
  cache.put(2, 20)
  assert [cache.get(1), cache.get(2)] == [1, 20]
quick_when_full:
  cache = LRUCache(60_000)
  for i in range(120_000):
      cache.put(i, i)
  assert [cache.get(59_999), cache.get(60_000)] == [-1, 60_000]
each_has_its_own_space:
  large = LRUCache(2)
  small = LRUCache(1)
  large.put(1, 10)
  large.put(2, 20)
  small.put(1, 30)
  small.put(2, 40)
  assert [large.get(1), large.get(2)] == [10, 20]
  assert [small.get(1), small.get(2)] == [-1, 40]
""", """
class LRUCache:
    def __init__(self, capacity): self.capacity, self.items = capacity, {}
    def get(self, key):
        if key not in self.items: return -1
        value = self.items.pop(key); self.items[key] = value
        return value
    def put(self, key, value):
        self.items.pop(key, None); self.items[key] = value
        if len(self.items) > self.capacity: del self.items[next(iter(self.items))]
""", slow="""
class LRUCache:
    def __init__(self, capacity): self.capacity, self.items = capacity, []
    def get(self, key):
        for i, (k, v) in enumerate(self.items):
            if k == key: self.items.append(self.items.pop(i)); return v
        return -1
    def put(self, key, value):
        self.items = [x for x in self.items if x[0] != key] + [(key, value)]
        if len(self.items) > self.capacity: self.items.pop(0)
""", starter="""
class LRUCache:
    def __init__(self, capacity):
        pass

    def get(self, key):
        pass

    def put(self, key, value):
        pass
""", wrong=["""
class LRUCache:
    def __init__(self, capacity): LRUCache.capacity, self.items = capacity, {}
    def get(self, key):
        if key not in self.items: return -1
        value = self.items.pop(key); self.items[key] = value
        return value
    def put(self, key, value):
        self.items.pop(key, None); self.items[key] = value
        if len(self.items) > self.capacity: del self.items[next(iter(self.items))]
"""])

P("kth-smallest-element-in-a-bst", "kth_smallest(root, k)", """
In a binary search tree, everything on a node's left is smaller and everything on its right is bigger. Return the k-th smallest value, where 1 means the smallest.
""", """
example: kth_smallest(tree(3, 1, 4, None, 2), 1) == 1
in_the_middle: kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 3) == 3
the_biggest: kth_smallest(tree(2, 1, 3), 3) == 3
one_node: kth_smallest(tree(9), 1) == 9
the_root: kth_smallest(tree(5, 3, 6, 2, 4, None, None, 1), 5) == 5
with_gaps: kth_smallest(tree(20, 10, 30), 2) == 20
negative: kth_smallest(tree(0, -50, 8, None, -3), 2) == -3
zero_counts: kth_smallest(tree(5, 0, 8), 1) == 0
""", """
stack = []
while True:
    while root: stack.append(root); root = root.left
    root = stack.pop(); k -= 1
    if not k: return root.val
    root = root.right
""", uses="tree")
