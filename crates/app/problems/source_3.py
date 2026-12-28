# Top Interview 150: arrays, text, two pointers, sliding window, grids, lookups, intervals and stacks.
from build import P

P("merge-sorted-array", "merge(first, m, second, n)", """
Both lists are in order. The first has m numbers followed by n zeros that only make room, and the second has n numbers. Merge them all into the first list, in order, by changing it without returning anything.
[1, 2, 3, 0, 0, 0] and [2, 5, 6] becomes [1, 2, 2, 3, 5, 6]
""", """
example: after([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3) == [1, 2, 2, 3, 5, 6]
only_room: after([0], 0, [1], 1) == [1]
second_is_smaller: after([4, 5, 6, 0, 0, 0], 3, [1, 2, 3], 3) == [1, 2, 3, 4, 5, 6]
real_zeros: after([-3, 0, 9, 0, 0], 3, [-4, 0], 2) == [-4, -3, 0, 0, 9]
second_is_empty:
  assert after([2, 0], 1, [1], 1) == [1, 2]
  assert after([1], 1, [], 0) == [1]
""", """
while n:
    if m and first[m - 1] > second[n - 1]: first[m + n - 1] = first[m - 1]; m -= 1
    else: first[m + n - 1] = second[n - 1]; n -= 1
""", helpers="""
def after(first, m, second, n):
    merge(first, m, second, n)
    return first
""", wrong=["first[m:] = second", "first = sorted(first[:m] + second)"])

P("remove-element", "remove_element(numbers, value)", """
Remove every copy of the value from the list, and return how many numbers are left. The ones that are left must be at the start of the same list, in any order. What comes after them doesn't matter.
[3, 2, 2, 3] without 3 -> 2, and the list starts with [2, 2]
""", """
example: after([3, 2, 2, 3], 3) == [2, 2]
in_between: after([0, 1, 2, 2, 3, 0, 4, 2], 2) == [0, 0, 1, 3, 4]
not_there: after([1, 2], 5) == [1, 2]
all_of_them: after([7, 7, 7], 7) == []
at_the_end: after([4, 5], 5) == [4]
empty_list: after([], 1) == []
""", """
k = 0
for n in numbers:
    if n != value: numbers[k] = n; k += 1
return k
""", helpers="""
def after(numbers, value):
    count = remove_element(numbers, value)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can\'t be how many are left"
    return sorted(numbers[:count])
""", wrong=["for n in numbers:\n    if n == value: numbers.remove(n)\nreturn len(numbers)", "return len(numbers) - numbers.count(value)",
            "k = 0\nfor n in numbers:\n    if n != value: numbers[k] = n; k += 1\nreturn k - len(numbers) if k < len(numbers) else k"])

P("remove-duplicates-from-sorted-array", "remove_duplicates(numbers)", """
The list is in order. Keep each number once, and return how many different ones there are. They must be at the start of the same list, still in order. What comes after them doesn't matter.
[1, 1, 2] -> 2, and the list starts with [1, 2]
""", """
example: after([1, 1, 2]) == [1, 2]
several: after([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) == [0, 1, 2, 3, 4]
nothing_twice: after([1, 2, 3]) == [1, 2, 3]
all_equal: after([5, 5, 5, 5]) == [5]
one_number: after([9]) == [9]
negative_numbers: after([-3, -3, -1, 0, 0]) == [-3, -1, 0]
long_list: after(sorted(list(range(30_000)) * 3)) == list(range(30_000))
""", """
k = 0
for n in numbers:
    if not k or numbers[k - 1] != n: numbers[k] = n; k += 1
return k
""", helpers="""
def after(numbers):
    count = remove_duplicates(numbers)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can\'t be how many are left"
    return numbers[:count]
""", wrong=["return len(set(numbers))", "numbers = sorted(set(numbers))\nreturn len(numbers)",
            "kept = sorted(set(numbers)); removed = len(numbers) - len(kept)\nnumbers[:len(kept)] = kept\nreturn -removed if removed else len(kept)"])

P("remove-duplicates-from-sorted-array-ii", "remove_extras(numbers)", """
The list is in order. Keep each number at most twice, and return how many are left. They must be at the start of the same list, still in order. What comes after them doesn't matter. Try it without making a second list.
[1, 1, 1, 2, 2, 3] -> 5, and the list starts with [1, 1, 2, 2, 3]
""", """
example: after([1, 1, 1, 2, 2, 3]) == [1, 1, 2, 2, 3]
four_times: after([0, 0, 1, 1, 1, 1, 2, 3, 3]) == [0, 0, 1, 1, 2, 3, 3]
all_equal: after([4, 4, 4, 4, 4]) == [4, 4]
one_number: after([1]) == [1]
just_two: after([6, 6]) == [6, 6]
nothing_twice: after([1, 2, 3, 4]) == [1, 2, 3, 4]
""", """
k = 0
for n in numbers:
    if k < 2 or numbers[k - 2] != n: numbers[k] = n; k += 1
return k
""", helpers="""
def after(numbers):
    count = remove_extras(numbers)
    assert isinstance(count, int), "return how many are left"
    assert 0 <= count <= len(numbers), "that can\'t be how many are left"
    return numbers[:count]
""", wrong=["k = 0\nfor i, n in enumerate(numbers):\n    if i < 2 or numbers[i - 2] != n: numbers[k] = n; k += 1\nreturn k",
            "k = 0\nfor n in numbers:\n    if not k or numbers[k - 1] != n: numbers[k] = n; k += 1\nreturn k",
            "k = 0\nfor n in numbers:\n    if k < 2 or numbers[k - 2] != n: numbers[k] = n; k += 1\nreturn k - len(numbers) if k < len(numbers) else k"])

P("rotate-array", "rotate(numbers, k)", """
Move every number k places to the right. Numbers that fall off the end come back at the start. Change the list itself, without returning anything. k can be more than the length of the list.
[1, 2, 3, 4, 5, 6, 7] and 3 becomes [5, 6, 7, 1, 2, 3, 4]
""", """
example: after([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
half_way: after([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
more_than_the_length: after([1, 2, 3], 4) == [3, 1, 2]
two_numbers: after([1, 2], 1) == [2, 1]
full_circle:
  assert after([1, 2, 3], 5) == [2, 3, 1]
  assert after([1, 2, 3], 3) == [1, 2, 3]
  assert after([1, 2, 3], 0) == [1, 2, 3]
long_list: after(list(range(60_000)), 30_000) == list(range(30_000, 60_000)) + list(range(30_000))
""", """
k %= len(numbers)
numbers[:] = numbers[len(numbers) - k:] + numbers[:len(numbers) - k]
""", helpers="""
def after(numbers, k):
    rotate(numbers, k)
    return numbers
""", slow="""
for _ in range(k % len(numbers)):
    last = numbers[-1]
    for i in range(len(numbers) - 1, 0, -1): numbers[i] = numbers[i - 1]
    numbers[0] = last
""", wrong=["numbers = numbers[-k:] + numbers[:-k]", "numbers[:] = numbers[-k:] + numbers[:-k]", "numbers[:] = numbers[k:] + numbers[:k]"])

P("best-time-to-buy-and-sell-stock-ii", "max_profit(prices)", """
Each number is a share's price on one day. You can buy and sell as often as you like, but hold only one share at a time. You may sell and buy again on the same day. Return the biggest total profit.
[7, 1, 5, 3, 6, 4] -> 7, from buying at 1 and 3, and selling at 5 and 6
""", """
example: max_profit([7, 1, 5, 3, 6, 4]) == 7
only_rising: max_profit([1, 2, 3, 4, 5]) == 4
only_falling: max_profit([7, 6, 4, 3, 1]) == 0
one_day: max_profit([5]) == 0
never_changes: max_profit([3, 3, 3]) == 0
up_and_down: max_profit([1, 9, 1, 9]) == 16
flat_in_the_middle: max_profit([2, 5, 5, 8]) == 6
""", """
return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))
""", wrong=["best, low = 0, prices[0]\nfor p in prices: low = min(low, p); best = max(best, p - low)\nreturn best", "return max(0, prices[-1] - prices[0])"])

P("jump-game", "can_reach_end(jumps)", """
You start at the first position. Each number is how far you can jump from there at most, to the right. Return True if you can get to the last position. The list can be very long, so marking every position you can reach from each one is too slow.
[2, 3, 1, 1, 4] -> True, but [3, 2, 1, 0, 4] -> False, because you always end up at the 0
""", """
example: can_reach_end([2, 3, 1, 1, 4]) == True
stuck: can_reach_end([3, 2, 1, 0, 4]) == False
already_there: can_reach_end([0]) == True
stuck_at_once: can_reach_end([0, 1]) == False
over_the_zeros: can_reach_end([3, 0, 0, 1]) == True
a_long_jump_isnt_best: can_reach_end([2, 5, 0, 0, 0, 0, 1]) == True
just_too_short: can_reach_end([1, 1, 0, 1]) == False
many_positions: can_reach_end(list(range(60_000, 0, -1)) + [0, 0]) == False
""", """
far = 0
for i, jump in enumerate(jumps):
    if i > far: return False
    far = max(far, i + jump)
return True
""", slow="""
reached = [True] + [False] * (len(jumps) - 1)
for i, jump in enumerate(jumps):
    if reached[i]:
        for j in range(i + 1, min(len(jumps), i + jump + 1)): reached[j] = True
return reached[-1]
""", wrong=["return 0 not in jumps[:-1]", "i = 0\nwhile i < len(jumps) - 1:\n    if not jumps[i]: return False\n    i += jumps[i]\nreturn True"])

P("jump-game-ii", "fewest_jumps(jumps)", """
You start at the first position. Each number is how far you can jump from there at most, to the right. Return the smallest number of jumps to the last position. It can always be reached. The list can be very long, so trying every jump from every position is too slow.
[2, 3, 1, 1, 4] -> 2, going one step to the 3 and then to the end
""", """
example: fewest_jumps([2, 3, 1, 1, 4]) == 2
with_a_zero: fewest_jumps([2, 3, 0, 1, 4]) == 2
already_there: fewest_jumps([0]) == 0
two_positions: fewest_jumps([1, 2]) == 1
one_at_a_time: fewest_jumps([1, 1, 1, 1]) == 3
the_longest_jump_isnt_best: fewest_jumps([4, 1, 1, 3, 1, 1, 1]) == 2
many_positions: fewest_jumps(list(range(50_000, 0, -1)) + [0]) == 1
the_biggest_number_isnt_best: fewest_jumps([3, 4, 1, 3, 0, 0, 0]) == 2
""", """
count = end = far = 0
for i in range(len(jumps) - 1):
    far = max(far, i + jumps[i])
    if i == end: count += 1; end = far
return count
""", slow="""
best = [0] + [len(jumps)] * (len(jumps) - 1)
for i, jump in enumerate(jumps):
    for j in range(i + 1, min(len(jumps), i + jump + 1)): best[j] = min(best[j], best[i] + 1)
return best[-1]
""", wrong=["i = count = 0\nwhile i < len(jumps) - 1: i += max(1, jumps[i]); count += 1\nreturn count"])

P("h-index", "h_index(citations)", """
Each number says how often one of a researcher's papers was cited. Return the biggest h for which at least h papers were cited at least h times each.
[3, 0, 6, 1, 5] -> 3, because three papers have at least 3 citations
""", """
example: h_index([3, 0, 6, 1, 5]) == 3
mostly_ones: h_index([1, 3, 1]) == 1
never_cited: h_index([0, 0]) == 0
one_famous_paper: h_index([100]) == 1
exactly_enough: h_index([4, 4, 4, 4]) == 4
more_papers_than_citations: h_index([2, 2, 2, 2, 2]) == 2
two_papers: h_index([11, 15]) == 2
""", """
ordered = sorted(citations, reverse=True)
return sum(c > i for i, c in enumerate(ordered))
""", wrong=["return sorted(citations)[len(citations) // 2]", "ordered = sorted(citations, reverse=True)\nreturn sum(c > i + 1 for i, c in enumerate(ordered))"])

P("insert-delete-getrandom-o1", "class RandomSet", """
Build a set that can also pick one of its items at random, each with the same chance. add and remove return True if they changed anything, and False if the item was already there, or wasn't there. All three must be quick, however many items there are. pick is only used when there's something to pick.
""", """
example:
  items = RandomSet()
  assert items.add(1) == True
  assert items.remove(2) == False
  assert items.add(2) == True
  assert items.pick() in (1, 2)
  assert items.remove(1) == True
  assert items.add(2) == False
  assert items.pick() == 2
removed_ones_stay_away:
  items = RandomSet()
  for x in range(10):
      items.add(x)
  for x in range(0, 10, 2):
      assert items.remove(x) == True
  assert {items.pick() for _ in range(500)} == {1, 3, 5, 7, 9}
removing_one_after_another:
  items = RandomSet()
  for x in (1, 2, 3):
      items.add(x)
  assert items.remove(1) == True
  assert items.remove(3) == True
  assert items.remove(3) == False
  assert items.pick() == 2
back_again:
  items = RandomSet()
  items.add(5)
  assert items.remove(5) == True
  assert items.add(5) == True
  assert items.pick() == 5
equal_chances:
  items = RandomSet()
  for x in range(4):
      items.add(x)
  picked = [items.pick() for _ in range(8_000)]
  assert all(1_600 < picked.count(x) < 2_400 for x in range(4)), "some are picked much more often"
quick:
  items = RandomSet()
  for x in range(100_000):
      assert items.add(x) == True
      assert 0 <= items.pick() <= x
  for x in reversed(range(100_000)):
      assert items.remove(x) == True
""", """
class RandomSet:
    def __init__(self): self.items, self.at = [], {}
    def add(self, x):
        if x in self.at: return False
        self.at[x] = len(self.items); self.items.append(x)
        return True
    def remove(self, x):
        if x not in self.at: return False
        i, last = self.at[x], self.items.pop()
        if last != x: self.items[i] = last; self.at[last] = i
        del self.at[x]
        return True
    def pick(self):
        import random
        return random.choice(self.items)
""", slow="""
class RandomSet:
    def __init__(self): self.items = set()
    def add(self, x):
        new = x not in self.items; self.items.add(x); return new
    def remove(self, x):
        old = x in self.items; self.items.discard(x); return old
    def pick(self):
        import random
        return random.choice(sorted(self.items))
""", starter="""
class RandomSet:
    def __init__(self):
        pass

    def add(self, x):
        pass

    def remove(self, x):
        pass

    def pick(self):
        pass
""", wrong=["""
class RandomSet:
    def __init__(self): self.items, self.at = [], {}
    def add(self, x):
        if x in self.at: return False
        self.at[x] = len(self.items); self.items.append(x)
        return True
    def remove(self, x):
        if x not in self.at: return False
        self.items[self.at.pop(x)] = self.items[-1]; self.items.pop()
        return True
    def pick(self):
        import random
        return random.choice(self.items)
"""])

P("gas-station", "start_station(gas, cost)", """
Petrol stations stand in a circle. At station i you get gas[i] litres, and driving on to the next one takes cost[i] litres. You start with an empty tank. Return the station from which you can drive all the way round, or -1 if there isn't one. There's never more than one. There can be very many stations, so trying each one as the start is too slow.
gas [1, 2, 3, 4, 5] and cost [3, 4, 5, 1, 2] -> 3
""", """
example: start_station([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
not_enough: start_station([2, 3, 4], [3, 4, 3]) == -1
one_station: start_station([5], [4]) == 0
one_station_too_little: start_station([4], [5]) == -1
the_last: start_station([1, 1, 4], [2, 2, 1]) == 2
exactly_enough: start_station([3, 1, 1], [1, 2, 2]) == 0
not_where_you_gain_most: start_station([3, 4, 1], [1, 1, 6]) == 0
many_stations: start_station([2] * 30_000 + [0], [1] * 30_000 + [30_001]) == -1
the_first_that_looks_good_isnt: start_station([2, 1, 5], [1, 3, 3]) == 2
""", """
if sum(gas) < sum(cost): return -1
start = tank = 0
for i, (g, c) in enumerate(zip(gas, cost)):
    tank += g - c
    if tank < 0: start, tank = i + 1, 0
return start
""", slow="""
for start in range(len(gas)):
    tank = 0
    for i in range(len(gas)):
        at = (start + i) % len(gas)
        tank += gas[at] - cost[at]
        if tank < 0: break
    else: return start
return -1
""", wrong=["return max(range(len(gas)), key=lambda i: gas[i] - cost[i]) if sum(gas) >= sum(cost) else -1"])

P("candy", "fewest_sweets(ratings)", """
Children stand in a row, each with a rating. Everyone gets at least one sweet, and a child with a higher rating than the one next to them gets more sweets than that neighbour. Return the smallest number of sweets you need. There can be very many children.
[1, 0, 2] -> 5, handing out 2, 1 and 2
""", """
example: fewest_sweets([1, 0, 2]) == 5
equal_neighbours: fewest_sweets([1, 2, 2]) == 4
one_child: fewest_sweets([3]) == 1
falling: fewest_sweets([5, 4, 3, 2, 1]) == 15
all_equal: fewest_sweets([2, 2, 2]) == 3
up_and_then_down: fewest_sweets([1, 3, 4, 5, 2]) == 11
two_hills: fewest_sweets([1, 2, 87, 87, 87, 2, 1]) == 13
many_children: fewest_sweets(list(range(5_000, 0, -1)) * 10) == 125_025_000
both_sides_equally_long: fewest_sweets([1, 2, 1]) == 4
""", """
sweets = [1] * len(ratings)
for i in range(1, len(ratings)):
    if ratings[i] > ratings[i - 1]: sweets[i] = sweets[i - 1] + 1
for i in range(len(ratings) - 2, -1, -1):
    if ratings[i] > ratings[i + 1]: sweets[i] = max(sweets[i], sweets[i + 1] + 1)
return sum(sweets)
""", slow="""
sweets, changed = [1] * len(ratings), True
while changed:
    changed = False
    for i in range(len(ratings)):
        for j in (i - 1, i + 1):
            if 0 <= j < len(ratings) and ratings[i] > ratings[j] and sweets[i] <= sweets[j]: sweets[i] = sweets[j] + 1; changed = True
return sum(sweets)
""", wrong=["sweets = [1] * len(ratings)\nfor i in range(1, len(ratings)):\n    if ratings[i] > ratings[i - 1]: sweets[i] = sweets[i - 1] + 1\nreturn sum(sweets)",
            "sweets = [1] * len(ratings)\nfor i in range(1, len(ratings)):\n    if ratings[i] > ratings[i - 1]: sweets[i] = sweets[i - 1] + 1\nfor i in range(len(ratings) - 2, -1, -1):\n    if ratings[i] > ratings[i + 1]: sweets[i] = sweets[i + 1] + 1\nreturn sum(sweets)"])

P("roman-to-integer", "from_roman(text)", """
Turn a Roman number into an ordinary one. I is 1, V 5, X 10, L 50, C 100, D 500 and M 1000. Letters are added up, but a smaller letter just before a bigger one is taken away instead: IV is 4 and CM is 900.
"MCMXCIV" -> 1994
""", """
example: from_roman("MCMXCIV") == 1994
adding_only: from_roman("LVIII") == 58
three: from_roman("III") == 3
four: from_roman("IV") == 4
forty_nine: from_roman("XLIX") == 49
one_letter: from_roman("D") == 500
the_biggest: from_roman("MMMCMXCIX") == 3999
four_hundred: from_roman("CDXLIV") == 444
""", """
worth = dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000); total = last = 0
for c in reversed(text):
    total += worth[c] if worth[c] >= last else -worth[c]; last = worth[c]
return total
""", wrong=["return sum(dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)[c] for c in text)"])

P("integer-to-roman", "to_roman(number)", """
Turn a number from 1 to 3999 into a Roman one. I is 1, V 5, X 10, L 50, C 100, D 500 and M 1000. Write the biggest parts first. Fours and nines take one away from the next letter up: 4 is IV, 9 is IX, 40 is XL, 90 is XC, 400 is CD and 900 is CM.
3749 -> "MMMDCCXLIX"
""", """
example: to_roman(3749) == "MMMDCCXLIX"
adding_only: to_roman(58) == "LVIII"
nines: to_roman(1994) == "MCMXCIV"
four: to_roman(4) == "IV"
one: to_roman(1) == "I"
four_hundred: to_roman(400) == "CD"
round_number: to_roman(1000) == "M"
the_biggest: to_roman(3999) == "MMMCMXCIX"
""", """
text = ""
for worth, letters in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
    text += letters * (number // worth); number %= worth
return text
""", wrong=["text = ''\nfor worth, letter in [(1000, 'M'), (500, 'D'), (100, 'C'), (50, 'L'), (10, 'X'), (5, 'V'), (1, 'I')]:\n    text += letter * (number // worth); number %= worth\nreturn text"])

P("length-of-last-word", "last_word_length(text)", """
Return how many letters the last word has. Words are separated by one or more spaces, and there can be spaces at either end. There's at least one word.
"Hello World" -> 5
""", """
example: last_word_length("Hello World") == 5
spaces_at_the_end: last_word_length("   fly me   to   the moon  ") == 4
several_words: last_word_length("luffy is still joyboy") == 6
one_letter: last_word_length("a") == 1
one_letter_and_a_space: last_word_length("a ") == 1
space_first: last_word_length("  word") == 4
shorter_than_the_first: last_word_length("another day") == 3
""", """
return len(text.split()[-1])
""", wrong=["return len(text.split(' ')[-1])", "return len(text.split()[0])"])

P("longest-common-prefix", "common_prefix(words)", """
Return the longest start that all the words share. It's an empty text if they don't share any.
["flower", "flow", "flight"] -> "fl"
""", """
example: common_prefix(["flower", "flow", "flight"]) == "fl"
nothing_shared: common_prefix(["dog", "racecar", "car"]) == ""
one_word: common_prefix(["alone"]) == "alone"
first_is_shortest: common_prefix(["a", "ab"]) == "a"
second_is_shortest: common_prefix(["interview", "inter", "internet"]) == "inter"
an_empty_word: common_prefix(["", "b"]) == ""
only_the_start_counts: common_prefix(["cir", "car"]) == "c"
last_one_differs: common_prefix(["same", "same", "some"]) == "s"
the_middle_one_differs: common_prefix(["ab", "x", "abc"]) == ""
the_middle_length_differs: common_prefix(["abc", "a", "bb"]) == ""
""", """
a, b = min(words), max(words); i = 0
while i < len(a) and a[i] == b[i]: i += 1
return a[:i]
""", wrong=["return ''.join(c[0] for c in zip(*words) if len(set(c)) == 1)", "i = 0\nwhile i < min(map(len, words[:2])) and words[0][i] == words[1][i]: i += 1\nreturn words[0][:i]"])

P("reverse-words-in-a-string", "reverse_words(text)", """
Return the words in the opposite order, with exactly one space between them and none at either end. The text can have extra spaces anywhere.
"the sky is blue" -> "blue is sky the"
""", """
example: reverse_words("the sky is blue") == "blue is sky the"
spaces_around: reverse_words("  hello world  ") == "world hello"
spaces_between: reverse_words("a good   example") == "example good a"
one_word: reverse_words("word") == "word"
one_word_with_spaces: reverse_words("  word ") == "word"
capitals_and_digits: reverse_words("Room 42 B") == "B 42 Room"
many_spaces: reverse_words("a" + " " * 9 + "b") == "b a"
""", """
return " ".join(reversed(text.split()))
""", wrong=["return ' '.join(text.split(' ')[::-1])", "return ' '.join(text.split())[::-1]"])

P("zigzag-conversion", "zigzag(text, rows)", """
Write the letters in a zigzag: down to the last row, up again to the first, and so on. Then read it row by row. With 3 rows, "PAYPALISHIRING" is written like this:
P...A...H...N
A.P.L.S.I.I.G
Y...I...R....
So the answer is "PAHN" + "APLSIIG" + "YIR".
""", """
example: zigzag("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
four_rows: zigzag("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"
one_row: zigzag("ABC", 1) == "ABC"
two_rows: zigzag("ABCDE", 2) == "ACEBD"
more_rows_than_letters: zigzag("AB", 5) == "AB"
just_turned_back: zigzag("ABCDE", 4) == "ABCED"
one_letter: zigzag("A", 2) == "A"
""", """
if rows == 1: return text
lines, row, step = [""] * rows, 0, 1
for c in text:
    lines[row] += c
    if row == 0: step = 1
    elif row == rows - 1: step = -1
    row += step
return "".join(lines)
""", wrong=["return ''.join(text[i::rows] for i in range(rows))"])

P("find-the-index-of-the-first-occurrence-in-a-string", "find_text(text, part)", """
Return the position where part first appears in the text, or -1 if it doesn't. Write the search yourself, without find, index or in.
"sadbutsad" and "sad" -> 0
""", """
example: find_text("sadbutsad", "sad") == 0
not_there: find_text("leetcode", "leeto") == -1
at_the_end: find_text("hello", "lo") == 3
nearly_there_before: find_text("mississippi", "issip") == 4
starts_again_inside: find_text("aaab", "aab") == 1
too_long: find_text("a", "aaa") == -1
all_of_it: find_text("abc", "abc") == 0
nearly_there_twice: find_text("aabaab", "aaab") == -1
""", """
for i in range(len(text) - len(part) + 1):
    if text[i:i + len(part)] == part: return i
return -1
""", wrong=["j = 0\nfor i, c in enumerate(text):\n    j = j + 1 if c == part[j] else 0\n    if j == len(part): return i - j + 1\nreturn -1", "for i in range(len(text) - len(part)):\n    if text[i:i + len(part)] == part: return i\nreturn -1"])

P("text-justification", "justify(words, width)", """
Lay out the words in lines of exactly the given width. Put as many words as fit on each line, with at least one space between them. Then spread out the spaces so that the line is full. If they don't divide evenly, the gaps on the left get one more.
The last line, and any line with only one word, isn't spread out: use single spaces, and fill the end with spaces. Return the lines.
""", """
example: justify(["This", "is", "an", "example", "of", "text", "justification."], 16) == ["This    is    an", "example  of text", "justification.  "]
one_word_on_a_line: justify(["What", "must", "be", "acknowledgment", "shall", "be"], 16) == ["What   must   be", "acknowledgment  ", "shall be        "]
one_word: justify(["a"], 3) == ["a  "]
fits_exactly: justify(["ab", "cd"], 5) == ["ab cd"]
extra_space_goes_left: justify(["a", "b", "c", "d"], 6) == ["a  b c", "d     "]
each_word_fills_a_line: justify(["abc", "def"], 3) == ["abc", "def"]
two_extra_spaces: justify(["a", "b", "c", "d", "efghij"], 9) == ["a  b  c d", "efghij   "]
""", """
lines, line = [], []
for word in words:
    if sum(map(len, line)) + len(line) + len(word) > width:
        room, gaps = width - sum(map(len, line)), len(line) - 1
        if gaps: lines.append("".join(w + " " * (room // gaps + (i < room % gaps)) for i, w in enumerate(line[:-1])) + line[-1])
        else: lines.append(line[0].ljust(width))
        line = []
    line.append(word)
return lines + [" ".join(line).ljust(width)]
""", wrong=["""
lines, line = [], []
for word in words:
    if sum(map(len, line)) + len(line) + len(word) > width:
        room, gaps = width - sum(map(len, line)), len(line) - 1
        if gaps: lines.append("".join(w + " " * (room // gaps + (gaps - 1 - i < room % gaps)) for i, w in enumerate(line[:-1])) + line[-1])
        else: lines.append(line[0].ljust(width))
        line = []
    line.append(word)
return lines + [" ".join(line).ljust(width)]
""", """
lines, line = [], []
for word in words:
    if sum(map(len, line)) + len(line) + len(word) > width: lines.append(" ".join(line).ljust(width)); line = []
    line.append(word)
return lines + [" ".join(line).ljust(width)]
"""])

P("is-subsequence", "is_subsequence(part, text)", """
Return True if you can get part by removing some letters from the text, or none, without changing the order of the rest.
"ace" is in "abcde" in this way, but "aec" isn't
""", """
example: is_subsequence("abc", "ahbgdc") == True
one_letter_missing: is_subsequence("axc", "ahbgdc") == False
nothing_to_find: is_subsequence("", "abc") == True
wrong_order: is_subsequence("ba", "ab") == False
needs_two: is_subsequence("aa", "ab") == False
all_of_it: is_subsequence("abc", "abc") == True
empty_text: is_subsequence("a", "") == False
needs_a_later_copy: is_subsequence("ba", "aba") == True
""", """
letters = iter(text)
return all(c in letters for c in part)
""", wrong=["return all(c in text for c in part)", "return all(text.count(c) >= part.count(c) for c in part)", "return part in text"])

P("two-sum-ii-input-array-is-sorted", "two_sum(numbers, target)", """
The numbers are in order. Find the two that add up to the target, and return their positions, the smaller one first. Here positions count from 1. There's always exactly one answer. Try it without storing anything extra. The list can be very long, so trying every pair is too slow.
[2, 7, 11, 15] and 9 -> [1, 2]
""", """
example: two_sum([2, 7, 11, 15], 9) == [1, 2]
first_and_last: two_sum([2, 3, 4], 6) == [1, 3]
negative_numbers: two_sum([-1, 0], -1) == [1, 2]
same_number_twice: two_sum([1, 3, 3, 8], 6) == [2, 3]
at_the_end: two_sum([1, 2, 3, 4, 100], 104) == [4, 5]
long_list: two_sum(list(range(50_000)) + [200_000, 300_000], 500_000) == [50_001, 50_002]
""", """
i, j = 0, len(numbers) - 1
while numbers[i] + numbers[j] != target:
    if numbers[i] + numbers[j] < target: i += 1
    else: j -= 1
return [i + 1, j + 1]
""", slow="""
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target: return [i + 1, j + 1]
""", wrong=["i, j = 0, len(numbers) - 1\nwhile numbers[i] + numbers[j] != target:\n    if numbers[i] + numbers[j] < target: i += 1\n    else: j -= 1\nreturn [i, j]",
            "for i, n in enumerate(numbers):\n    if target - n in numbers: return [i + 1, numbers.index(target - n) + 1]"])

P("minimum-size-subarray-sum", "shortest_run(target, numbers)", """
Find the shortest run of neighbouring numbers that adds up to the target or more. Return its length, or 0 if there isn't one. All the numbers are above zero. The list can be very long, so trying every start and end is too slow.
7 and [2, 3, 1, 2, 4, 3] -> 2, for 4 + 3
""", """
example: shortest_run(7, [2, 3, 1, 2, 4, 3]) == 2
one_is_enough: shortest_run(4, [1, 4, 4]) == 1
never_enough: shortest_run(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
all_of_them: shortest_run(15, [1, 2, 3, 4, 5]) == 5
more_than_the_target: shortest_run(5, [9]) == 1
at_the_start: shortest_run(10, [8, 5, 1, 1, 1]) == 2
only_neighbours_count: shortest_run(9, [5, 1, 1, 5]) == 4
long_list: shortest_run(40_000, [1] * 40_000) == 40_000
in_the_middle: shortest_run(8, [4, 5, 1, 6, 4, 3]) == 2
""", """
best, start, total = len(numbers) + 1, 0, 0
for i, n in enumerate(numbers):
    total += n
    while total >= target: best = min(best, i - start + 1); total -= numbers[start]; start += 1
return best if best <= len(numbers) else 0
""", slow="""
best = 0
for i in range(len(numbers)):
    total = 0
    for j in range(i, len(numbers)):
        total += numbers[j]
        if total >= target:
            if not best or j - i + 1 < best: best = j - i + 1
            break
return best
""", wrong=["best, start, total = 0, 0, 0\nfor i, n in enumerate(numbers):\n    total += n\n    while total > target: total -= numbers[start]; start += 1\n    if total == target: best = min(best or i - start + 1, i - start + 1)\nreturn best",
            "total = 0\nfor i, n in enumerate(sorted(numbers, reverse=True)):\n    total += n\n    if total >= target: return i + 1\nreturn 0"])

P("substring-with-concatenation-of-all-words", "find_all_words(text, words)", """
All the words have the same length. Find every position in the text where all of them follow each other directly, in any order, each used exactly as often as it's in the list. Return the positions in any order. There can be 20,000 words, so counting them all again at every position is too slow.
"barfoothefoobarman" with ["foo", "bar"] -> [0, 9], for "barfoo" and "foobar"
""", """
example: sorted(find_all_words("barfoothefoobarman", ["foo", "bar"])) == [0, 9]
one_word_too_few: sorted(find_all_words("wordgoodgoodgoodbestword", ["word", "good", "best", "word"])) == []
overlapping: sorted(find_all_words("barfoofoobarthefoobarman", ["bar", "foo", "the"])) == [6, 9, 12]
the_same_word_twice: sorted(find_all_words("ababab", ["ab", "ab"])) == [0, 2]
any_position: sorted(find_all_words("xabcd", ["cd", "ab"])) == [1]
one_letter_words: sorted(find_all_words("aaa", ["a", "a"])) == [0, 1]
text_too_short: sorted(find_all_words("ab", ["ab", "cd"])) == []
long_text: sorted(find_all_words("a" * 40_000, ["a"] * 20_000)) == list(range(20_001))
after_a_repeated_word: sorted(find_all_words("abac", ["a", "b", "c"])) == [1]
""", """
from collections import Counter
size, need, found = len(words[0]), Counter(words), []
for offset in range(size):
    have, count = Counter(), 0
    for i in range(offset, len(text) - size + 1, size):
        word = text[i:i + size]; have[word] += 1; count += 1
        while have[word] > need[word]:
            first = i - (count - 1) * size
            have[text[first:first + size]] -= 1; count -= 1
        if count == len(words):
            first = i - (count - 1) * size
            found.append(first); have[text[first:first + size]] -= 1; count -= 1
return found
""", slow="""
from collections import Counter
size, need = len(words[0]), Counter(words)
return [i for i in range(len(text) - size * len(words) + 1) if Counter([text[i + j * size:i + (j + 1) * size] for j in range(len(words))]) == need]
""", wrong=["from collections import Counter\nsize, need = len(words[0]), Counter(words)\nreturn [i for i in range(0, len(text) - size * len(words) + 1, size) if Counter(text[i + j * size:i + (j + 1) * size] for j in range(len(words))) == need]",
            "size, need = len(words[0]), set(words)\nreturn [i for i in range(len(text) - size * len(words) + 1) if {text[i + j * size:i + (j + 1) * size] for j in range(len(words))} == need]"])

P("valid-sudoku", "is_valid(board)", """
The board is nine rows of nine characters, where "." is an empty cell. Return True if no digit is in the same row, column or 3 by 3 block twice. It doesn't matter whether the puzzle can be solved.
""", """
example: is_valid(GOOD) == True
twice_in_a_row: is_valid(changed(0, 6, "5")) == False
twice_in_a_column: is_valid(changed(8, 0, "5")) == False
twice_in_a_block: is_valid(changed(2, 0, "3")) == False
empty_board: is_valid(["." * 9] * 9) == True
one_more_that_fits: is_valid(changed(0, 2, "4")) == True
twice_in_the_last_row: is_valid(changed(8, 1, "7")) == False
twice_in_the_last_column: is_valid(changed(0, 8, "1")) == False
twice_in_the_last_block: is_valid(changed(7, 6, "7")) == False
nines_count_too: is_valid(changed(0, 8, "9")) == False
""", """
seen = set()
for r in range(9):
    for c in range(9):
        d = board[r][c]
        if d != ".":
            for key in [("row", r, d), ("column", c, d), (r // 3, c // 3, d)]:
                if key in seen: return False
                seen.add(key)
return True
""", helpers="""
GOOD = [
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
]


def changed(row, column, digit):
    # The good board with one more digit.
    board = [list(line) for line in GOOD]
    board[row][column] = digit
    return ["".join(line) for line in board]
""", wrong=["for line in board + [''.join(c) for c in zip(*board)]:\n    digits = line.replace('.', '')\n    if len(set(digits)) < len(digits): return False\nreturn True",
            "for line in board + [''.join(board[r + i][c + j] for i in range(3) for j in range(3)) for r in (0, 3, 6) for c in (0, 3, 6)]:\n    digits = line.replace('.', '')\n    if len(set(digits)) < len(digits): return False\nreturn True"])

P("rotate-image", "rotate(grid)", """
Turn the square grid a quarter to the right, so that the first row becomes the last column. Change the grid itself, without returning anything. Try it without making a second grid.
[[1, 2], [3, 4]] becomes [[3, 1], [4, 2]]
""", """
example: after([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
two_by_two: after([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]
four_by_four: after([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]) == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
equal_numbers: after([[1, 1], [2, 2]]) == [[2, 1], [2, 1]]
""", """
grid[:] = [list(row) for row in zip(*reversed(grid))]
""", helpers="""
def after(grid):
    rotate(grid)
    return [list(row) for row in grid]
""", wrong=["grid[:] = [list(row) for row in zip(*grid)]", "grid[:] = [list(row) for row in zip(*grid)][::-1]", "grid = [list(row) for row in zip(*reversed(grid))]"])

P("set-matrix-zeroes", "spread_zeros(grid)", """
Wherever there's a 0 in the grid, make its whole row and column 0. Only the zeros that were there from the start count. Change the grid itself, without returning anything.
[[1, 0], [1, 1]] becomes [[0, 0], [1, 0]]
""", """
example: after([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
two_zeros: after([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]) == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
one_row: after([[1, 0, 3]]) == [[0, 0, 0]]
one_column: after([[1], [0]]) == [[0], [0]]
in_the_corner: after([[1, 2], [3, 0]]) == [[1, 0], [0, 0]]
no_zeros:
  assert after([[1, 0]]) == [[0, 0]]
  assert after([[1, 2], [3, 4]]) == [[1, 2], [3, 4]]
only_the_first_column: after([[1, 0], [1, 1]]) == [[0, 0], [1, 0]]
negative_numbers:
  assert after([[-1, 2], [3, 0]]) == [[-1, 0], [0, 0]]
  assert after([[-1, 2], [3, 4]]) == [[-1, 2], [3, 4]]
""", """
rows = {r for r, row in enumerate(grid) if 0 in row}
columns = {c for row in grid for c, n in enumerate(row) if n == 0}
for r, row in enumerate(grid):
    for c in range(len(row)):
        if r in rows or c in columns: row[c] = 0
""", helpers="""
def after(grid):
    spread_zeros(grid)
    return grid
""", wrong=["for r in range(len(grid)):\n    for c in range(len(grid[0])):\n        if grid[r][c] == 0:\n            for i in range(len(grid)): grid[i][c] = 0\n            for i in range(len(grid[0])): grid[r][i] = 0",
            "for row in grid:\n    if 0 in row: row[:] = [0] * len(row)"])

P("game-of-life", "next_step(grid)", """
Each cell is alive (1) or dead (0), and has up to eight neighbours, also diagonally. All cells change at the same moment: a live cell stays alive with two or three live neighbours, a dead one comes alive with exactly three, and every other cell is dead. Change the grid itself to the next step, without returning anything.
""", """
example: after([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]) == [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]
three_make_a_fourth: after([[1, 1], [1, 0]]) == [[1, 1], [1, 1]]
turning_line: after([[0, 1, 0], [0, 1, 0], [0, 1, 0]]) == [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
lonely: after([[1]]) == [[0]]
crowded: after([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
one_row: after([[1, 1, 1, 0]]) == [[0, 1, 0, 0]]
four_neighbours_are_too_many: after([[0, 1, 0], [1, 1, 1], [0, 1, 0]]) == [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
""", """
old = [row[:] for row in grid]
for r in range(len(grid)):
    for c in range(len(grid[0])):
        near = sum(old[i][j] for i in range(max(0, r - 1), min(len(grid), r + 2)) for j in range(max(0, c - 1), min(len(grid[0]), c + 2))) - old[r][c]
        grid[r][c] = int(near == 3 or near == 2 and old[r][c] == 1)
""", helpers="""
def after(grid):
    next_step(grid)
    return grid
""", wrong=["old = grid\nfor r in range(len(grid)):\n    for c in range(len(grid[0])):\n        near = sum(old[i][j] for i in range(max(0, r - 1), min(len(grid), r + 2)) for j in range(max(0, c - 1), min(len(grid[0]), c + 2))) - old[r][c]\n        grid[r][c] = int(near == 3 or near == 2 and old[r][c] == 1)",
            "old = [row[:] for row in grid]\nfor r in range(len(grid)):\n    for c in range(len(grid[0])):\n        near = sum(old[i][j] for i, j in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)) if 0 <= i < len(grid) and 0 <= j < len(grid[0]))\n        grid[r][c] = int(near == 3 or near == 2 and old[r][c] == 1)"])

P("isomorphic-strings", "same_shape(first, second)", """
Both texts have the same length. Return True if you can get the second by swapping each letter of the first for another one: the same letter always becomes the same letter, and two different letters never become the same. A letter may stay as it is.
"egg" and "add" -> True, but "foo" and "bar" -> False
""", """
example: same_shape("egg", "add") == True
one_becomes_two: same_shape("foo", "bar") == False
longer: same_shape("paper", "title") == True
two_become_one: same_shape("badc", "baba") == False
two_become_one_short: same_shape("ab", "aa") == False
unchanged: same_shape("a", "a") == True
swapped: same_shape("ab", "ba") == True
other_places: same_shape("aab", "abb") == False
""", """
return len(set(first)) == len(set(second)) == len(set(zip(first, second)))
""", wrong=["seen = {}\nreturn all(seen.setdefault(a, b) == b for a, b in zip(first, second))"])

P("word-pattern", "follows(pattern, text)", """
Each letter of the pattern stands for one word of the text. Return True if they match up: the same letter is always the same word, different letters are different words, and there are as many words as letters.
"abba" and "dog cat cat dog" -> True
""", """
example: follows("abba", "dog cat cat dog") == True
last_word_differs: follows("abba", "dog cat cat fish") == False
one_letter_for_two_words: follows("aaaa", "dog cat cat dog") == False
two_letters_for_one_word: follows("abba", "dog dog dog dog") == False
too_many_words: follows("aaa", "aa aa aa aa") == False
too_few_words: follows("ab", "dog") == False
one_word: follows("a", "a") == True
other_order: follows("abba", "dog cat dog cat") == False
letters_as_words: follows("ab", "b c") == True
""", """
words = text.split()
return len(words) == len(pattern) and len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))
""", wrong=["words, seen = text.split(), {}\nreturn len(words) == len(pattern) and all(seen.setdefault(a, b) == b for a, b in zip(pattern, words))",
            "words = text.split()\nreturn len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))"])

P("group-anagrams", "group_anagrams(words)", """
Put together the words that have exactly the same letters, each the same number of times. Return a list of groups. The groups, and the words in them, can be in any order.
["eat", "tan", "tea"] -> [["eat", "tea"], ["tan"]]
""", """
example: groups(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
one_word: groups(group_anagrams(["a"])) == [["a"]]
empty_text: groups(group_anagrams([""])) == [[""]]
how_often_matters: groups(group_anagrams(["aab", "abb", "baa"])) == [["aab", "baa"], ["abb"]]
the_same_word_twice: groups(group_anagrams(["x", "y", "x"])) == [["x", "x"], ["y"]]
nothing_together: groups(group_anagrams(["ab", "abc", "c"])) == [["ab"], ["abc"], ["c"]]
many_letters: groups(group_anagrams(["b" * 11 + "c", "b" + "c" * 11])) == [["b" * 11 + "c"], ["b" + "c" * 11]]
other_letters_with_the_same_sum: groups(group_anagrams(["ad", "bc"])) == [["ad"], ["bc"]]
""", """
found = {}
for word in words: found.setdefault("".join(sorted(word)), []).append(word)
return list(found.values())
""", helpers="""
def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)
""", wrong=["found = {}\nfor word in words: found.setdefault(frozenset(word), []).append(word)\nreturn list(found.values())", "found = {}\nfor word in words: found.setdefault(''.join(sorted(word)), set()).add(word)\nreturn [list(g) for g in found.values()]"])

P("happy-number", "is_happy(number)", """
Square each digit of the number and add up the squares. Do the same with the result, again and again. Return True if you reach 1, and False if it goes round in circles forever.
19 -> True: 1 + 81 = 82, 64 + 4 = 68, 36 + 64 = 100, 1
""", """
example: is_happy(19) == True
in_circles: is_happy(2) == False
already_one: is_happy(1) == True
seven: is_happy(7) == True
four: is_happy(4) == False
with_zeros: is_happy(100) == True
longer: is_happy(1_111_111) == True
three: is_happy(3) == False
""", """
seen = set()
while number not in seen: seen.add(number); number = sum(int(d) ** 2 for d in str(number))
return number == 1
""", wrong=["while number > 9: number = sum(int(d) ** 2 for d in str(number))\nreturn number == 1"])

P("contains-duplicate-ii", "nearby_duplicate(numbers, k)", """
Return True if the same number is at two different positions that are at most k apart. The list can be very long, so comparing every pair is too slow.
[1, 2, 3, 1] and 3 -> True
""", """
example: nearby_duplicate([1, 2, 3, 1], 3) == True
next_to_each_other: nearby_duplicate([1, 0, 1, 1], 1) == True
too_far: nearby_duplicate([1, 2, 3, 1, 2, 3], 2) == False
first_far_and_then_near: nearby_duplicate([4, 1, 2, 3, 4, 4], 1) == True
one_too_far: nearby_duplicate([5, 6, 5], 1) == False
zero_apart: nearby_duplicate([1, 1], 0) == False
one_number: nearby_duplicate([1], 5) == False
long_list: nearby_duplicate(list(range(60_000)), 60_000) == False
""", """
last = {}
for i, n in enumerate(numbers):
    if n in last and i - last[n] <= k: return True
    last[n] = i
return False
""", slow="""
for i in range(len(numbers)):
    for j in range(i + 1, min(len(numbers), i + k + 1)):
        if numbers[i] == numbers[j]: return True
return False
""", wrong=["first = {}\nfor i, n in enumerate(numbers):\n    if i - first.setdefault(n, i) in range(1, k + 1): return True\nreturn False", "return len(set(numbers)) < len(numbers)",
            "last = {}\nfor i, n in enumerate(numbers):\n    if n in last and i - last[n] < k: return True\n    last[n] = i\nreturn False"])

P("longest-consecutive-sequence", "longest_run(numbers)", """
Find the longest run of numbers that follow each other, such as 1, 2, 3, 4. They can be anywhere in the list. Return how long the run is. Try it without sorting, so that the time only grows with the length of the list.
[100, 4, 200, 1, 3, 2] -> 4
""", """
example: longest_run([100, 4, 200, 1, 3, 2]) == 4
longer: longest_run([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
empty_list: longest_run([]) == 0
the_same_number_twice: longest_run([1, 2, 0, 1]) == 3
negative_numbers: longest_run([-2, 5, 0, -1]) == 3
one_number: longest_run([9]) == 1
nothing_follows: longest_run([10, 5, 1]) == 1
long_list: longest_run(list(range(60_000, 0, -1))) == 60_000
""", """
there, best = set(numbers), 0
for n in there:
    if n - 1 not in there:
        end = n
        while end in there: end += 1
        best = max(best, end - n)
return best
""", slow="""
there, best = set(numbers), 0
for n in numbers:
    end = n
    while end in there: end += 1
    best = max(best, end - n)
return best
""", wrong=["if not numbers: return 0\nnumbers = sorted(numbers); best = run = 1\nfor a, b in zip(numbers, numbers[1:]):\n    run = run + 1 if b == a + 1 else 1\n    best = max(best, run)\nreturn best"])

P("summary-ranges", "describe(numbers)", """
The numbers are in order and all different. Describe them as briefly as you can: write "2->5" for numbers that follow each other, from the first to the last, and just "7" for one on its own. Return the texts in order. The numbers can be as small and as big as fits in 32 bits.
[0, 1, 2, 4, 5, 7] -> ["0->2", "4->5", "7"]
""", """
example: describe([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
singles_in_between: describe([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"]
empty_list: describe([]) == []
one_number: describe([5]) == ["5"]
one_range: describe([1, 2, 3]) == ["1->3"]
negative_numbers: describe([-3, -2, 0]) == ["-3->-2", "0"]
""", """
answer, i = [], 0
while i < len(numbers):
    j = i
    while j + 1 < len(numbers) and numbers[j + 1] == numbers[j] + 1: j += 1
    answer.append(str(numbers[i]) if i == j else f"{numbers[i]}->{numbers[j]}"); i = j + 1
return answer
""", wrong=["answer, start = [], 0\nfor i in range(1, len(numbers)):\n    if numbers[i] != numbers[i - 1] + 1:\n        answer.append(str(numbers[start]) if start == i - 1 else f'{numbers[start]}->{numbers[i - 1]}'); start = i\nreturn answer"])

P("minimum-number-of-arrows-to-burst-balloons", "fewest_arrows(balloons)", """
Each balloon covers the wall from its first number to its second, both included. An arrow shot straight up at any point bursts every balloon that covers that point. Return the smallest number of arrows that bursts them all. The numbers can be as small and as big as fits in 32 bits.
[[10, 16], [2, 8], [1, 6], [7, 12]] -> 2, for example at 6 and 11
""", """
example: fewest_arrows([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
all_apart: fewest_arrows([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
touching: fewest_arrows([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
one_balloon: fewest_arrows([[1, 2]]) == 1
the_same_place: fewest_arrows([[1, 5], [1, 5]]) == 1
two_inside_a_big_one: fewest_arrows([[1, 10], [2, 3], [4, 5]]) == 2
negative_numbers: fewest_arrows([[-5, -1], [-3, 2], [1, 4]]) == 2
the_most_at_once_isnt_best: fewest_arrows([[1, 2], [2, 4], [2, 4], [3, 5], [3, 5], [5, 6]]) == 2
""", """
count, at = 0, float("-inf")
for a, b in sorted(balloons, key=lambda x: x[1]):
    if a > at: count += 1; at = b
return count
""", wrong=["count, end = 0, float('-inf')\nfor a, b in sorted(balloons):\n    if a > end: count += 1; end = b\n    else: end = max(end, b)\nreturn count", "count, at = 0, float('-inf')\nfor a, b in sorted(balloons, key=lambda x: x[1]):\n    if a >= at: count += 1; at = b\nreturn count"])

P("simplify-path", "simplify(path)", """
Shorten the path of a folder. It starts with "/". One dot means the same folder, two dots mean one folder up, and several slashes count as one. Other names, even "...", are ordinary folders. Going up from the top stays at the top. The answer starts with "/" and has no "/" at the end, unless it's just "/".
"/home/user/Documents/../Pictures" -> "/home/user/Pictures"
""", """
example: simplify("/home/user/Documents/../Pictures") == "/home/user/Pictures"
slash_at_the_end: simplify("/home/") == "/home"
two_slashes: simplify("/home//foo/") == "/home/foo"
up_from_the_top: simplify("/../") == "/"
three_dots: simplify("/.../a/../b/c/../d/./") == "/.../b/d"
up_twice: simplify("/a/./b/../../c/") == "/c"
only_the_top: simplify("/") == "/"
dots_in_a_name: simplify("/.hidden/..x") == "/.hidden/..x"
two_slashes_first: simplify("//home//user") == "/home/user"
""", """
folders = []
for name in path.split("/"):
    if name == "..": folders = folders[:-1]
    elif name not in ("", "."): folders.append(name)
return "/" + "/".join(folders)
""", wrong=["folders = []\nfor name in path.split('/'):\n    if name.startswith('..'): folders = folders[:-1]\n    elif name not in ('', '.'): folders.append(name)\nreturn '/' + '/'.join(folders)",
            "folders = []\nfor name in path.split('/'):\n    if name == '..': folders.pop()\n    elif name not in ('', '.'): folders.append(name)\nreturn '/' + '/'.join(folders)"])
