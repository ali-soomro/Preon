# The C++ side and the random tests of source_3.py. See M in build.py for the format.
from build import M, ints, different, word, table

def make(r):
    first, second = sorted(ints(r, -20, 20, 0, 5)), sorted(ints(r, -20, 20, 1, 5))
    return first + [0] * len(second), len(first), second, len(second)
M("merge-sorted-array", """
void merge(vector<int>& first, int m, vector<int>& second, int n) {
    while (n) {
        if (m && first[m - 1] > second[n - 1]) {
            first[m + n - 1] = first[m - 1];
            m--;
        } else {
            first[m + n - 1] = second[n - 1];
            n--;
        }
    }
}
""", make, ask="after({args})", helpers="""
vector<int> after(vector<int> first, int m, vector<int> second, int n) {
    merge(first, m, second, n);
    return first;
}
""", tests="""
all_equal: after([2, 2, 0, 0], 2, [2, 2], 2) == [2, 2, 2, 2]
second_is_bigger: after([1, 2, 0, 0], 2, [3, 4], 2) == [1, 2, 3, 4]
taking_turns: after([1, 3, 5, 0, 0, 0], 3, [2, 4, 6], 3) == [1, 2, 3, 4, 5, 6]
only_negative_numbers: after([-5, -1, 0, 0], 2, [-3, -2], 2) == [-5, -3, -2, -1]
second_is_longer: after([4, 0, 0, 0], 1, [1, 5, 9], 3) == [1, 4, 5, 9]
long_lists: after(list(range(0, 400, 2)) + [0] * 200, 200, list(range(1, 400, 2)), 200) == list(range(400))
""")

M("remove-element", """
int remove_element(vector<int>& numbers, int value) {
    int kept = 0;
    for (int n : numbers)
        if (n != value) numbers[kept++] = n;
    return kept;
}
""", lambda r: (ints(r, 0, 4, 3, 9), r.randint(0, 4)), ask="after({args})", helpers="""
vector<int> after(vector<int> numbers, int value) {
    int count = remove_element(numbers, value);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    sort(numbers.begin(), numbers.end());
    return numbers;
}
""", tests="""
only_that_number: after([3], 3) == []
one_other_number: after([3], 2) == [3]
next_to_each_other: after([2, 2, 3, 2, 2, 2], 2) == [3]
removing_zeros: after([0, 1, 0, 2, 0], 0) == [1, 2]
at_both_ends: after([6, 1, 2, 6], 6) == [1, 2]
others_stay_twice: after([5, -1, 5, 8], -1) == [5, 5, 8]
""")

M("remove-duplicates-from-sorted-array", """
int remove_duplicates(vector<int>& numbers) {
    int kept = 0;
    for (int n : numbers)
        if (!kept || numbers[kept - 1] != n) numbers[kept++] = n;
    return kept;
}
""", lambda r: (sorted(ints(r, -5, 5, 2, 11)),), ask="after({args})", helpers="""
vector<int> after(vector<int> numbers) {
    int count = remove_duplicates(numbers);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    return numbers;
}
""", tests="""
two_equal: after([1, 1]) == [1]
only_the_last_is_there_twice: after([1, 2, 3, 3]) == [1, 2, 3]
only_the_first_is_there_twice: after([1, 1, 2, 3]) == [1, 2, 3]
zeros_first: after([0, 0, 0, 1]) == [0, 1]
far_apart: after([-1000, -1000, 0, 1000, 1000]) == [-1000, 0, 1000]
""", cpp_tests="""
long_list:
  assert(after(sorted(repeated(range(0, 30'000), 3))) == range(0, 30'000));
""")

M("remove-duplicates-from-sorted-array-ii", """
int remove_extras(vector<int>& numbers) {
    int kept = 0;
    for (int n : numbers)
        if (kept < 2 || numbers[kept - 2] != n) numbers[kept++] = n;
    return kept;
}
""", lambda r: (sorted(ints(r, 0, r.randint(1, 4), 3, 12)),), ask="after({args})", helpers="""
vector<int> after(vector<int> numbers) {
    int count = remove_extras(numbers);
    assert(count >= 0 && count <= numbers.size() && "that's more than there were");
    numbers.resize(count);
    return numbers;
}
""", tests="""
three_at_the_end: after([1, 2, 3, 3, 3]) == [1, 2, 3, 3]
three_of_each: after([1, 1, 1, 2, 2, 2, 3, 3, 3]) == [1, 1, 2, 2, 3, 3]
two_of_each: after([1, 1, 2, 2, 3, 3]) == [1, 1, 2, 2, 3, 3]
negative_numbers: after([-2, -2, -2, -1, 0, 0, 0]) == [-2, -2, -1, 0, 0]
long_list: after([0] * 200 + [1] * 200) == [0, 0, 1, 1]
""")

M("rotate-array", """
void rotate(vector<int>& numbers, int k) {
    k %= numbers.size();
    reverse(numbers.begin(), numbers.end());
    reverse(numbers.begin(), numbers.begin() + k);
    reverse(numbers.begin() + k, numbers.end());
}
""", lambda r: (different(r, -20, 30, 2, 8), r.randint(1, 12)), ask="after({args})", helpers="""
vector<int> after(vector<int> numbers, int k) {
    rotate(numbers, k);
    return numbers;
}
""", slow="""
void rotate(vector<int>& numbers, int k) {
    for (k %= numbers.size(); k > 0; k--) {
        int last = numbers.back();
        for (int i = numbers.size() - 1; i > 0; i--) numbers[i] = numbers[i - 1];
        numbers[0] = last;
    }
}
""", tests="""
by_one: after([1, 2, 3, 4], 1) == [4, 1, 2, 3]
all_but_one: after([1, 2, 3, 4], 3) == [2, 3, 4, 1]
many_times_round: after([1, 2, 3], 100) == [3, 1, 2]
equal_numbers: after([1, 1, 2], 1) == [2, 1, 1]
big_k: after([1, 2], 1_000_001) == [2, 1]
""", cpp_tests="""
long_list:
  assert(after(range(0, 400'000), 200'000) == joined(range(200'000, 400'000), range(0, 200'000)));
""")

M("best-time-to-buy-and-sell-stock-ii", """
int max_profit(vector<int>& prices) {
    int total = 0;
    for (int i = 1; i < prices.size(); i++) total += max(0, prices[i] - prices[i - 1]);
    return total;
}
""", lambda r: (ints(r, 0, 20, 2, 9),), tests="""
two_days: max_profit([3, 8]) == 5
two_falling_days: max_profit([8, 3]) == 0
falls_and_then_rises: max_profit([5, 3, 1, 4, 6]) == 5
small_dips: max_profit([1, 4, 3, 6, 5, 9]) == 10
free_shares: max_profit([0, 5, 0, 5]) == 10
many_days: max_profit([1, 2, 4, 2, 5, 7, 2, 4, 9, 0]) == 15
""")

M("jump-game", """
bool can_reach_end(vector<int>& jumps) {
    int far = 0;
    for (int i = 0; i < jumps.size(); i++) {
        if (i > far) return false;
        far = max(far, i + jumps[i]);
    }
    return true;
}
""", lambda r: (ints(r, 0, 3, 3, 10),), slow="""
bool can_reach_end(vector<int>& jumps) {
    int size = jumps.size();
    vector<char> reached(size);
    reached[0] = true;
    for (int i = 0; i < size; i++)
        if (reached[i])
            for (int j = i + 1; j < size && j <= i + jumps[i]; j++) reached[j] = true;
    return reached[size - 1];
}
""", tests="""
one_position: can_reach_end([5]) == True
zero_at_the_end: can_reach_end([1, 0]) == True
zero_in_the_middle: can_reach_end([1, 0, 1]) == False
exactly_far_enough: can_reach_end([2, 0, 0]) == True
one_short: can_reach_end([3, 0, 0, 0, 1]) == False
far_past_the_end: can_reach_end([9, 0, 0]) == True
the_second_zero_stops_you: can_reach_end([2, 0, 2, 0, 0, 1]) == False
""", cpp_tests="""
many_positions:
  vector<int> jumps = joined(range(400'000, 0, -1), {0, 0});
  assert(can_reach_end(jumps) == false);
""")

def make(r):
    jumps, far = ints(r, 0, 4, 3, 11), 0
    for i, jump in enumerate(jumps):
        if i > far: return None
        far = max(far, i + jump)
    return jumps,
M("jump-game-ii", """
int fewest_jumps(vector<int>& jumps) {
    int count = 0, end = 0, far = 0;
    for (int i = 0; i + 1 < jumps.size(); i++) {
        far = max(far, i + jumps[i]);
        if (i == end) {
            count++;
            end = far;
        }
    }
    return count;
}
""", make, slow="""
int fewest_jumps(vector<int>& jumps) {
    int size = jumps.size();
    vector<int> best(size, size);
    best[0] = 0;
    for (int i = 0; i < size; i++)
        for (int j = i + 1; j < size && j <= i + jumps[i]; j++) best[j] = min(best[j], best[i] + 1);
    return best[size - 1];
}
""", tests="""
far_past_the_end: fewest_jumps([9, 1, 1, 1]) == 1
exactly_far_enough: fewest_jumps([3, 0, 0, 5]) == 1
short_steps_first: fewest_jumps([1, 2, 1, 1, 1]) == 3
over_several_zeros: fewest_jumps([2, 3, 0, 0, 2, 0, 0]) == 3
a_long_one: fewest_jumps([7, 0, 9, 6, 9, 6, 1, 7, 9, 0, 1, 2, 9, 0, 3]) == 2
""", cpp_tests="""
many_positions:
  vector<int> jumps = joined(range(400'000, 0, -1), {0});
  assert(fewest_jumps(jumps) == 1);
""")

M("h-index", """
int h_index(vector<int>& citations) {
    sort(citations.rbegin(), citations.rend());
    int h = 0;
    while (h < citations.size() && citations[h] > h) h++;
    return h;
}
""", lambda r: (ints(r, 0, r.randint(3, 12), 1, 10),), tests="""
one_paper_never_cited: h_index([0]) == 0
all_very_famous: h_index([90, 80, 70]) == 3
cited_once_each: h_index([1, 1]) == 1
half_never_cited: h_index([5, 0, 5, 0, 5]) == 3
falling: h_index([10, 8, 5, 4, 3]) == 4
the_fourth_isnt_enough: h_index([25, 8, 5, 3, 3]) == 3
already_in_order: h_index([0, 1, 3, 5, 6]) == 3
""")

def make(r):
    calls, items = [], set()
    for _ in range(r.randint(9, 15)):
        if len(items) == 1 and r.random() < 0.5:
            calls.append(("pick",))
            continue
        x = r.randint(1, 5)
        move = "remove" if items and r.random() < 0.55 else "add"
        calls.append((move, x))
        (items.add if move == "add" else items.discard)(x)
    return calls if ("pick",) in calls else None
M("insert-delete-getrandom-o1", """
class RandomSet {
public:
    bool add(int x) {
        if (at.count(x)) return false;
        at[x] = items.size();
        items.push_back(x);
        return true;
    }
    bool remove(int x) {
        auto found = at.find(x);
        if (found == at.end()) return false;
        // The last one takes its place.
        items[found->second] = items.back();
        at[items.back()] = found->second;
        items.pop_back();
        at.erase(x);
        return true;
    }
    int pick() { return items[rand() % items.size()]; }
private:
    vector<int> items;
    unordered_map<int, int> at;
};
""", make, name="items", slow="""
class RandomSet {
public:
    bool add(int x) {
        if (find(items.begin(), items.end(), x) != items.end()) return false;
        items.push_back(x);
        return true;
    }
    bool remove(int x) {
        auto found = find(items.begin(), items.end(), x);
        if (found == items.end()) return false;
        items.erase(found);
        return true;
    }
    int pick() { return items[rand() % items.size()]; }
private:
    vector<int> items;
};
""", starter="""
class RandomSet {
public:
    RandomSet() {
        
    }

    bool add(int x) {
        
    }

    bool remove(int x) {
        
    }

    int pick() {
        
    }
};
""", tests="""
only_one_to_pick:
  items = RandomSet()
  assert items.add(-7) == True
  assert items.pick() == -7
  assert items.pick() == -7
remove_from_an_empty_one:
  items = RandomSet()
  assert items.remove(0) == False
  assert items.add(0) == True
  assert items.remove(0) == True
  assert items.remove(0) == False
adding_twice_keeps_one:
  items = RandomSet()
  assert items.add(3) == True
  assert items.add(3) == False
  assert items.remove(3) == True
  assert items.remove(3) == False
the_moved_one_can_be_removed:
  items = RandomSet()
  for x in (1, 2, 3, 4):
      items.add(x)
  assert items.remove(2) == True
  assert items.remove(4) == True
  assert items.remove(1) == True
  assert items.pick() == 3
two_separate_sets:
  one = RandomSet()
  other = RandomSet()
  assert one.add(1) == True
  assert other.add(1) == True
  assert one.remove(1) == True
  assert other.pick() == 1
""", cpp_tests="""
example:
  RandomSet items;
  assert(items.add(1) == true);
  assert(items.remove(2) == false);
  assert(items.add(2) == true);
  int picked = items.pick();
  assert(picked == 1 || picked == 2);
  assert(items.remove(1) == true);
  assert(items.add(2) == false);
  assert(items.pick() == 2);
removed_ones_stay_away:
  RandomSet items;
  for (int x = 0; x < 10; x++) items.add(x);
  for (int x = 0; x < 10; x += 2) assert(items.remove(x) == true);
  unordered_set<int> picked;
  for (int i = 0; i < 500; i++) picked.insert(items.pick());
  assert(picked == unordered_set<int>{1, 3, 5, 7, 9});
equal_chances:
  RandomSet items;
  for (int x = 0; x < 4; x++) items.add(x);
  vector<int> times(4);
  for (int i = 0; i < 8'000; i++) {
      int x = items.pick();
      assert(x >= 0 && x < 4);
      times[x]++;
  }
  for (int count : times) assert(count > 1'600 && count < 2'400 && "some are picked much more often");
quick:
  RandomSet items;
  for (int x = 0; x < 400'000; x++) {
      assert(items.add(x) == true);
      int picked = items.pick();
      assert(picked >= 0 && picked <= x);
  }
  for (int x = 399'999; x >= 0; x--) assert(items.remove(x) == true);
""")

def good_starts(gas, cost):
    found = []
    for start in range(len(gas)):
        tank = 0
        for i in range(len(gas)):
            at = (start + i) % len(gas)
            tank += gas[at] - cost[at]
            if tank < 0: break
        else: found.append(start)
    return found
def make(r):
    size = r.randint(2, 7)
    gas, cost = ints(r, 0, 9, size, size), ints(r, 1, 8, size, size)
    return (gas, cost) if len(good_starts(gas, cost)) <= 1 else None
M("gas-station", """
int start_station(vector<int>& gas, vector<int>& cost) {
    int total = 0, tank = 0, start = 0;
    for (int i = 0; i < gas.size(); i++) {
        total += gas[i] - cost[i];
        tank += gas[i] - cost[i];
        if (tank < 0) {
            start = i + 1;
            tank = 0;
        }
    }
    return total < 0 ? -1 : start;
}
""", make, slow="""
int start_station(vector<int>& gas, vector<int>& cost) {
    int size = gas.size();
    for (int start = 0; start < size; start++) {
        int tank = 0, i = 0;
        for (; i < size; i++) {
            int at = start + i < size ? start + i : start + i - size;
            tank += gas[at] - cost[at];
            if (tank < 0) break;
        }
        if (i == size) return start;
    }
    return -1;
}
""", tests="""
two_stations: start_station([1, 3], [2, 2]) == 1
not_enough_anywhere: start_station([1, 1], [2, 2]) == -1
the_last_drive_is_too_long: start_station([5, 1, 1], [1, 1, 6]) == -1
nothing_at_the_others: start_station([0, 0, 3], [1, 1, 1]) == 2
in_the_middle: start_station([1, 5, 1, 1], [2, 1, 2, 2]) == 1
the_first_gain_isnt_enough: start_station([5, 8, 2, 8], [6, 5, 6, 6]) == 3
""", cpp_tests="""
many_stations:
  vector<int> gas = joined(vector<int>(400'000, 2), {0});
  vector<int> cost = joined(vector<int>(400'000, 1), {400'001});
  assert(start_station(gas, cost) == -1);
""")

M("candy", """
int fewest_sweets(vector<int>& ratings) {
    int size = ratings.size(), total = 0;
    vector<int> sweets(size, 1);
    for (int i = 1; i < size; i++)
        if (ratings[i] > ratings[i - 1]) sweets[i] = sweets[i - 1] + 1;
    for (int i = size - 2; i >= 0; i--)
        if (ratings[i] > ratings[i + 1]) sweets[i] = max(sweets[i], sweets[i + 1] + 1);
    for (int count : sweets) total += count;
    return total;
}
""", lambda r: (ints(r, 0, 6, 2, 10),), slow="""
int fewest_sweets(vector<int>& ratings) {
    int size = ratings.size(), total = 0;
    vector<int> sweets(size, 1);
    for (bool changed = true; changed;) {
        changed = false;
        for (int i = 0; i < size; i++)
            for (int j : {i - 1, i + 1})
                if (j >= 0 && j < size && ratings[i] > ratings[j] && sweets[i] <= sweets[j]) {
                    sweets[i] = sweets[j] + 1;
                    changed = true;
                }
    }
    for (int count : sweets) total += count;
    return total;
}
""", tests="""
two_children: fewest_sweets([4, 9]) == 3
a_valley: fewest_sweets([3, 2, 1, 2, 3]) == 11
longer_way_down: fewest_sweets([1, 2, 4, 3, 2, 1]) == 13
longer_way_up: fewest_sweets([1, 2, 3, 4, 2, 1]) == 13
equal_at_the_top: fewest_sweets([1, 3, 3, 1]) == 6
equal_on_the_way_down: fewest_sweets([4, 3, 3, 2]) == 6
rising: fewest_sweets([1, 2, 3, 4]) == 10
""", cpp_tests="""
many_children:
  vector<int> ratings = joined(range(20'000, 0, -1), vector<int>(1'000'000, 1));
  assert(fewest_sweets(ratings) == 201'010'000);
""")

def roman(number):
    text = ""
    for worth, letters in [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        text += letters * (number // worth)
        number %= worth
    return text
M("roman-to-integer", """
int from_roman(string text) {
    unordered_map<char, int> worth = {{'I', 1}, {'V', 5}, {'X', 10}, {'L', 50}, {'C', 100}, {'D', 500}, {'M', 1000}};
    int total = 0;
    for (int i = 0; i < text.size(); i++) {
        int here = worth[text[i]];
        bool before_bigger = i + 1 < text.size() && here < worth[text[i + 1]];
        total += before_bigger ? -here : here;
    }
    return total;
}
""", lambda r: (roman(r.randint(1, 3999)),), tests="""
nine: from_roman("IX") == 9
forty: from_roman("XL") == 40
ninety_nine: from_roman("XCIX") == 99
nine_hundred: from_roman("CM") == 900
every_letter_once: from_roman("MDCLXVI") == 1666
taken_away_at_the_end: from_roman("MMXXIV") == 2024
""")

M("integer-to-roman", """
string to_roman(int number) {
    vector<pair<int, string>> parts = {{1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"}, {100, "C"}, {90, "XC"}, {50, "L"},
                                       {40, "XL"}, {10, "X"}, {9, "IX"}, {5, "V"}, {4, "IV"}, {1, "I"}};
    string text;
    for (auto& [worth, letters] : parts)
        for (; number >= worth; number -= worth) text += letters;
    return text;
}
""", lambda r: (r.randint(1, 3999),), tests="""
three: to_roman(3) == "III"
five: to_roman(5) == "V"
nine: to_roman(9) == "IX"
only_fours: to_roman(444) == "CDXLIV"
only_nines: to_roman(999) == "CMXCIX"
only_eights: to_roman(888) == "DCCCLXXXVIII"
zeros_in_between: to_roman(2001) == "MMI"
every_letter_once: to_roman(1666) == "MDCLXVI"
""")

def spaced(r, words, ends=True):
    text = " " * r.randint(0, 2 if ends else 0)
    for i, each in enumerate(words): text += (" " * r.choice([1, 1, 2, 3]) if i else "") + each
    return text + " " * r.choice([0, 0, 1, 3])
LETTERS = "abcdefghijklmnopqrstuvwxyz"
WORDS = "a an at by up day sun red blue moon tree river apple green winter yellow morning elephant".split()
M("length-of-last-word", """
int last_word_length(string text) {
    int end = text.size() - 1;
    while (text[end] == ' ') end--;
    int start = end;
    while (start >= 0 && text[start] != ' ') start--;
    return end - start;
}
""", lambda r: (spaced(r, [r.choice(WORDS) for _ in range(r.randint(1, 4))]),), tests="""
many_spaces_at_the_end: last_word_length("one three     ") == 5
space_and_one_letter: last_word_length(" a") == 1
one_long_word: last_word_length("incomprehensibilities") == 21
spaces_on_both_sides: last_word_length("   word   ") == 4
capitals: last_word_length("the END") == 3
one_letter_words: last_word_length("a b c") == 1
""")

def make(r):
    start = word(r, "abc", 0, 4)
    return [start + word(r, "abc", 0, 3) for _ in range(r.randint(2, 5))],
M("longest-common-prefix", """
string common_prefix(vector<string>& words) {
    string shared = words[0];
    for (string& word : words) {
        int i = 0;
        while (i < shared.size() && i < word.size() && shared[i] == word[i]) i++;
        shared.resize(i);
    }
    return shared;
}
""", make, tests="""
all_equal: common_prefix(["same", "same", "same"]) == "same"
growing: common_prefix(["ab", "abc", "abcd"]) == "ab"
shrinking: common_prefix(["abcd", "abc", "ab"]) == "ab"
an_empty_word_at_the_end: common_prefix(["abc", "abd", ""]) == ""
capitals_differ: common_prefix(["Hello", "hello"]) == ""
only_the_end_is_shared: common_prefix(["xab", "yab"]) == ""
""")

M("reverse-words-in-a-string", """
string reverse_words(string text) {
    string answer;
    int end = text.size();
    while (true) {
        while (end > 0 && text[end - 1] == ' ') end--;
        if (end == 0) return answer;
        int start = end;
        while (start > 0 && text[start - 1] != ' ') start--;
        if (!answer.empty()) answer += ' ';
        answer += text.substr(start, end - start);
        end = start;
    }
}
""", lambda r: (spaced(r, [r.choice(WORDS) for _ in range(r.randint(2, 5))]),), tests="""
two_words: reverse_words("first second") == "second first"
the_same_word_twice: reverse_words("no yes no no") == "no no yes no"
commas_stay_with_their_word: reverse_words("yes, no") == "no yes,"
one_letter_words: reverse_words("a b c") == "c b a"
spaces_only_at_the_end: reverse_words("up down   ") == "down up"
spaces_only_at_the_start: reverse_words("   up down") == "down up"
""")

M("zigzag-conversion", """
string zigzag(string text, int rows) {
    if (rows == 1) return text;
    vector<string> lines(rows);
    int row = 0, step = 1;
    for (char c : text) {
        lines[row] += c;
        if (row == 0) step = 1;
        else if (row == rows - 1) step = -1;
        row += step;
    }
    string answer;
    for (string& line : lines) answer += line;
    return answer;
}
""", lambda r: (word(r, LETTERS.upper(), 4, 16), r.randint(2, 6)), tests="""
as_many_rows_as_letters: zigzag("ABCD", 4) == "ABCD"
two_letters_in_two_rows: zigzag("AB", 2) == "AB"
three_letters_in_two_rows: zigzag("ABC", 2) == "ACB"
two_full_turns: zigzag("ABCDEFGHI", 3) == "AEIBDFHCG"
five_rows: zigzag("ABCDEFGHIJ", 5) == "AIBHJCGDFE"
symbols_and_small_letters: zigzag("a,B.c", 3) == "ac,.B"
one_row_of_many: zigzag("ZIGZAG", 1) == "ZIGZAG"
""")

M("find-the-index-of-the-first-occurrence-in-a-string", """
int find_text(string text, string part) {
    int last = (int)text.size() - (int)part.size();
    for (int i = 0; i <= last; i++) {
        int same = 0;
        while (same < part.size() && text[i + same] == part[same]) same++;
        if (same == part.size()) return i;
    }
    return -1;
}
""", lambda r: (word(r, "ab" if r.random() < 0.7 else "abc", 4, 12), word(r, "ab", 1, 4)), tests="""
first_of_several: find_text("xabxab", "ab") == 1
overlapping: find_text("aaaa", "aa") == 0
one_letter_at_the_end: find_text("abc", "c") == 2
one_letter_not_there: find_text("abc", "d") == -1
starts_again_after_four: find_text("abababc", "ababc") == 2
starts_again_after_five: find_text("abcabcabd", "abcabd") == 3
only_the_start_is_there: find_text("hello", "low") == -1
capitals_differ: find_text("Hello", "h") == -1
""")

def make(r):
    words = [word(r, LETTERS, 1, 7) for _ in range(r.randint(2, 8))]
    return words, r.randint(max(map(len, words)), 16)
M("text-justification", """
vector<string> justify(vector<string>& words, int width) {
    vector<string> lines;
    int count = words.size();
    for (int from = 0; from < count;) {
        int to = from, letters = 0;
        // Each word after the first one needs a space too.
        while (to < count && letters + words[to].size() + (to - from) <= width) letters += words[to++].size();
        int gaps = to - from - 1, room = width - letters;
        string line = words[from];
        for (int i = 0; i < gaps; i++) {
            int spaces = to == count ? 1 : room / gaps + (i < room % gaps);
            line += string(spaces, ' ') + words[from + 1 + i];
        }
        line.resize(width, ' ');
        lines.push_back(line);
        from = to;
    }
    return lines;
}
""", make, tests="""
the_last_line_is_full: justify(["ab", "cd", "ef", "gh"], 5) == ["ab cd", "ef gh"]
all_on_one_line: justify(["a", "b", "c"], 9) == ["a b c    "]
only_one_word_fits: justify(["one", "three", "two"], 6) == ["one   ", "three ", "two   "]
one_space_too_few: justify(["ab", "cd"], 4) == ["ab  ", "cd  "]
three_gaps_and_two_extra: justify(["a", "b", "c", "d", "longword"], 9) == ["a  b  c d", "longword "]
one_letter_wide: justify(["a", "b"], 1) == ["a", "b"]
a_long_sentence: justify(["Science", "is", "what", "we", "understand", "well", "enough", "to", "explain"], 20) == ["Science  is  what we", "understand      well", "enough to explain   "]
""")

def make(r):
    text = word(r, "abcd", 3, 10)
    if r.random() < 0.6: part = "".join(c for c in text if r.random() < 0.5)
    else: part = word(r, "abcd", 1, 4)
    return part, text
M("is-subsequence", """
bool is_subsequence(string part, string text) {
    int found = 0;
    for (char c : text)
        if (found < part.size() && part[found] == c) found++;
    return found == part.size();
}
""", make, tests="""
both_empty: is_subsequence("", "") == True
longer_than_the_text: is_subsequence("abcd", "abc") == False
only_the_last_letter: is_subsequence("c", "abc") == True
exactly_enough_copies: is_subsequence("aaa", "abaca") == True
one_copy_too_few: is_subsequence("aaaa", "abaca") == False
only_the_last_one_is_missing: is_subsequence("abx", "aabb") == False
capitals_differ: is_subsequence("A", "abc") == False
""")

def make(r):
    numbers = sorted(ints(r, -20, 30, 2, 9))
    a, b = r.sample(range(len(numbers)), 2)
    target = numbers[a] + numbers[b]
    pairs = sum(x + y == target for i, x in enumerate(numbers) for y in numbers[i + 1:])
    return (numbers, target) if pairs == 1 else None
M("two-sum-ii-input-array-is-sorted", """
vector<int> two_sum(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size() - 1;
    while (numbers[low] + numbers[high] != target) {
        if (numbers[low] + numbers[high] < target) low++;
        else high--;
    }
    return {low + 1, high + 1};
}
""", make, slow="""
vector<int> two_sum(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size(); j++)
            if (numbers[i] + numbers[j] == target) return {i + 1, j + 1};
    return {};
}
""", tests="""
two_zeros: two_sum([0, 0, 3, 4], 0) == [1, 2]
on_both_sides_of_zero: two_sum([-5, -3, 0, 2, 9], 6) == [2, 5]
in_the_middle: two_sum([1, 2, 6, 7, 20], 13) == [3, 4]
half_of_the_target_is_there_once: two_sum([1, 5, 9], 10) == [1, 3]
two_equal_numbers_at_the_end: two_sum([1, 2, 8, 8], 16) == [3, 4]
big_numbers: two_sum([-1_000_000_000, 5, 7, 1_000_000_000], 0) == [1, 4]
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(range(0, 400'000), {1'000'000, 2'000'000});
  assert(two_sum(numbers, 3'000'000) == vector<int>{400'001, 400'002});
""")

M("minimum-size-subarray-sum", """
int shortest_run(int target, vector<int>& numbers) {
    int best = INT_MAX, start = 0, total = 0;
    for (int i = 0; i < numbers.size(); i++) {
        total += numbers[i];
        while (total >= target) {
            best = min(best, i - start + 1);
            total -= numbers[start++];
        }
    }
    return best == INT_MAX ? 0 : best;
}
""", lambda r: (r.randint(5, 32), ints(r, 1, 9, 2, 11)), slow="""
int shortest_run(int target, vector<int>& numbers) {
    int best = 0;
    for (int i = 0; i < numbers.size(); i++) {
        int total = 0;
        for (int j = i; j < numbers.size(); j++) {
            total += numbers[j];
            if (total >= target) {
                if (!best || j - i + 1 < best) best = j - i + 1;
                break;
            }
        }
    }
    return best;
}
""", tests="""
one_number_too_small: shortest_run(4, [3]) == 0
exactly_one_number: shortest_run(3, [3]) == 1
one_less_than_the_target: shortest_run(7, [1, 2, 3]) == 0
the_last_number_alone: shortest_run(7, [1, 1, 1, 7]) == 1
a_big_one_ends_a_long_run: shortest_run(10, [1, 1, 1, 1, 1, 9]) == 2
more_than_the_target_is_fine: shortest_run(15, [5, 1, 3, 5, 10, 7, 4, 9, 2, 8]) == 2
""", cpp_tests="""
long_list:
  vector<int> numbers(400'000, 1);
  assert(shortest_run(400'000, numbers) == 400'000);
""")

def make(r):
    size = r.randint(1, 3)
    words = [word(r, "ab", size, size) for _ in range(r.randint(2, 3))]
    text = word(r, "abc", 0, 2)
    for _ in range(r.randint(1, 3)):
        text += "".join(r.sample(words, len(words))) + word(r, "abc", 0, 2)
    return text, words
M("substring-with-concatenation-of-all-words", """
vector<int> find_all_words(string text, vector<string>& words) {
    int size = words[0].size();
    unordered_map<string, int> need;
    for (string& word : words) need[word]++;
    vector<int> found;
    for (int offset = 0; offset < size; offset++) {
        // The words from start on, each at most as often as it's needed.
        unordered_map<string, int> have;
        int start = offset;
        for (int i = offset; i + size <= text.size(); i += size) {
            string word = text.substr(i, size);
            have[word]++;
            while (have[word] > need[word]) {
                have[text.substr(start, size)]--;
                start += size;
            }
            if (i + size - start == size * words.size()) found.push_back(start);
        }
    }
    return found;
}
""", make, ask="sorted({})", slow="""
vector<int> find_all_words(string text, vector<string>& words) {
    int size = words[0].size(), all = size * words.size();
    unordered_map<string, int> need;
    for (string& word : words) need[word]++;
    vector<int> found;
    for (int start = 0; start + all <= text.size(); start++) {
        unordered_map<string, int> have;
        for (int i = start; i < start + all; i += size) have[text.substr(i, size)]++;
        if (have == need) found.push_back(start);
    }
    return found;
}
""", tests="""
only_one_word: sorted(find_all_words("abcabc", ["abc"])) == [0, 3]
all_of_the_text: sorted(find_all_words("cdab", ["ab", "cd"])) == [0]
three_equal_words: sorted(find_all_words("aaaaaaaa", ["aa", "aa", "aa"])) == [0, 1, 2]
a_letter_in_between: sorted(find_all_words("abxcd", ["ab", "cd"])) == []
once_instead_of_twice: sorted(find_all_words("abcdab", ["ab", "ab"])) == []
in_a_longer_text: sorted(find_all_words("lingmindraboofooowingdingbarrwingmonkeypoundcake", ["fooo", "barr", "wing", "ding", "wing"])) == [13]
""", cpp_tests="""
long_text:
  vector<string> words(20'000, "a");
  assert(sorted(find_all_words(string(200'000, 'a'), words)) == range(0, 180'001));
""")

def make(r):
    return f'is_valid(changed({r.randrange(9)}, {r.randrange(9)}, "{r.randint(1, 9)}"))'
M("valid-sudoku", """
bool is_valid(vector<vector<char>>& board) {
    bool rows[9][9] = {}, columns[9][9] = {}, blocks[9][9] = {};
    for (int r = 0; r < 9; r++)
        for (int c = 0; c < 9; c++) {
            if (board[r][c] == '.') continue;
            int digit = board[r][c] - '1', block = r / 3 * 3 + c / 3;
            if (rows[r][digit] || columns[c][digit] || blocks[block][digit]) return false;
            rows[r][digit] = columns[c][digit] = blocks[block][digit] = true;
        }
    return true;
}
""", make, helpers="""
vector<vector<char>> board_of(const vector<string>& lines) {
    vector<vector<char>> board;
    for (const string& line : lines) board.push_back(vector<char>(line.begin(), line.end()));
    return board;
}

const vector<string> GOOD = {
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
};

// The good board with one more digit.
vector<vector<char>> changed(int row, int column, char digit) {
    vector<vector<char>> board = board_of(GOOD);
    board[row][column] = digit;
    return board;
}
""", tests="""
full_board:
  assert is_valid([
      "534678912",
      "672195348",
      "198342567",
      "859761423",
      "426853791",
      "713924856",
      "961537284",
      "287419635",
      "345286179",
  ]) == True
only_the_blocks_are_wrong:
  assert is_valid([
      "123456789",
      "234567891",
      "345678912",
      "456789123",
      "567891234",
      "678912345",
      "789123456",
      "891234567",
      "912345678",
  ]) == False
only_the_columns_are_wrong:
  assert is_valid([
      "123456789",
      "456789123",
      "789123456",
      "123456789",
      "456789123",
      "789123456",
      "123456789",
      "456789123",
      "789123456",
  ]) == False
one_digit_in_every_block:
  assert is_valid([
      "1........",
      "...1.....",
      "......1..",
      ".1.......",
      "....1....",
      ".......1.",
      "..1......",
      ".....1...",
      "........1",
  ]) == True
far_apart_in_a_row:
  assert is_valid(["........."] * 4 + ["2.......2"] + ["........."] * 4) == False
twice_in_the_middle_block:
  assert is_valid(["........."] * 3 + ["...8.....", ".........", ".....8..."] + ["........."] * 3) == False
""", cpp_tests="""
example:
  vector<vector<char>> board = board_of(GOOD);
  assert(is_valid(board) == true);
empty_board:
  vector<vector<char>> board(9, vector<char>(9, '.'));
  assert(is_valid(board) == true);
full_board:
  vector<vector<char>> board = board_of({
      "534678912",
      "672195348",
      "198342567",
      "859761423",
      "426853791",
      "713924856",
      "961537284",
      "287419635",
      "345286179",
  });
  assert(is_valid(board) == true);
only_the_blocks_are_wrong:
  vector<vector<char>> board = board_of({
      "123456789",
      "234567891",
      "345678912",
      "456789123",
      "567891234",
      "678912345",
      "789123456",
      "891234567",
      "912345678",
  });
  assert(is_valid(board) == false);
only_the_columns_are_wrong:
  vector<vector<char>> board = board_of({
      "123456789",
      "456789123",
      "789123456",
      "123456789",
      "456789123",
      "789123456",
      "123456789",
      "456789123",
      "789123456",
  });
  assert(is_valid(board) == false);
one_digit_in_every_block:
  vector<vector<char>> board = board_of({
      "1........",
      "...1.....",
      "......1..",
      ".1.......",
      "....1....",
      ".......1.",
      "..1......",
      ".....1...",
      "........1",
  });
  assert(is_valid(board) == true);
far_apart_in_a_row:
  vector<vector<char>> board(9, vector<char>(9, '.'));
  board[4][0] = board[4][8] = '2';
  assert(is_valid(board) == false);
twice_in_the_middle_block:
  vector<vector<char>> board(9, vector<char>(9, '.'));
  board[3][3] = board[5][5] = '8';
  assert(is_valid(board) == false);
""")

def make(r):
    size = r.choice([2, 3, 3, 4])
    return [ints(r, -9, 20, size, size) for _ in range(size)],
M("rotate-image", """
void rotate(vector<vector<int>>& grid) {
    reverse(grid.begin(), grid.end());
    for (int r = 0; r < grid.size(); r++)
        for (int c = 0; c < r; c++) swap(grid[r][c], grid[c][r]);
}
""", make, ask="after({args})", helpers="""
vector<vector<int>> after(vector<vector<int>> grid) {
    rotate(grid);
    return grid;
}
""", tests="""
only_one_corner: after([[1, 0, 0], [0, 0, 0], [0, 0, 0]]) == [[0, 0, 1], [0, 0, 0], [0, 0, 0]]
only_an_edge: after([[0, 1, 0], [0, 0, 0], [0, 0, 0]]) == [[0, 0, 0], [0, 0, 1], [0, 0, 0]]
negative_numbers: after([[-1, -2], [-3, -4]]) == [[-3, -1], [-4, -2]]
rows_become_columns: after([[1, 1, 1], [2, 2, 2], [3, 3, 3]]) == [[3, 2, 1], [3, 2, 1], [3, 2, 1]]
five_by_five: after([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20], [21, 22, 23, 24, 25]]) == [[21, 16, 11, 6, 1], [22, 17, 12, 7, 2], [23, 18, 13, 8, 3], [24, 19, 14, 9, 4], [25, 20, 15, 10, 5]]
""")

M("set-matrix-zeroes", """
void spread_zeros(vector<vector<int>>& grid) {
    int height = grid.size(), width = grid[0].size();
    vector<bool> rows(height), columns(width);
    for (int r = 0; r < height; r++)
        for (int c = 0; c < width; c++)
            if (grid[r][c] == 0) rows[r] = columns[c] = true;
    for (int r = 0; r < height; r++)
        for (int c = 0; c < width; c++)
            if (rows[r] || columns[c]) grid[r][c] = 0;
}
""", lambda r: (table(r, [0, 1, 2, 3, 4, 5, 6, -1], 4, 5),), ask="after({args})", helpers="""
vector<vector<int>> after(vector<vector<int>> grid) {
    spread_zeros(grid);
    return grid;
}
""", tests="""
in_the_first_corner: after([[0, 1], [2, 3]]) == [[0, 0], [0, 3]]
only_in_the_first_row: after([[1, 0, 2], [3, 4, 5], [6, 7, 8]]) == [[0, 0, 0], [3, 0, 5], [6, 0, 8]]
only_in_the_first_column: after([[1, 2, 3], [0, 4, 5], [6, 7, 8]]) == [[0, 2, 3], [0, 0, 0], [0, 7, 8]]
two_in_the_same_row: after([[1, 2, 3], [0, 4, 0]]) == [[0, 2, 0], [0, 0, 0]]
on_the_diagonal: after([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) == [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
in_the_last_corner: after([[1, 2, 3], [4, 5, 6], [7, 8, 0]]) == [[1, 2, 0], [4, 5, 0], [0, 0, 0]]
""")

M("game-of-life", """
void next_step(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size();
    vector<vector<int>> old = grid;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            int near = -old[r][c];
            for (int a = max(0, r - 1); a < min(rows, r + 2); a++)
                for (int b = max(0, c - 1); b < min(columns, c + 2); b++) near += old[a][b];
            grid[r][c] = near == 3 || (near == 2 && old[r][c]);
        }
}
""", lambda r: (table(r, [0, 1], 4, 5),), ask="after({args})", helpers="""
vector<vector<int>> after(vector<vector<int>> grid) {
    next_step(grid);
    return grid;
}
""", tests="""
two_die: after([[1, 1]]) == [[0, 0]]
one_column: after([[1], [1], [1]]) == [[0], [1], [0]]
lying_line: after([[0, 0, 0], [1, 1, 1], [0, 0, 0]]) == [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
edges_dont_meet: after([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]]) == [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
born_in_the_middle: after([[1, 0, 1], [0, 0, 0], [0, 1, 0]]) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
two_lines: after([[0, 0, 0, 0], [0, 1, 1, 1], [1, 1, 1, 0], [0, 0, 0, 0]]) == [[0, 0, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 0, 0]]
""")

def make(r):
    first = word(r, "abcd", 3, 7)
    become = dict(zip("abcd", r.sample("abcdxyz", 4)))
    second = [become[c] for c in first]
    if r.random() < 0.55: second[r.randrange(len(second))] = r.choice(second)
    return first, "".join(second)
M("isomorphic-strings", """
bool same_shape(string first, string second) {
    unordered_map<char, char> there, back;
    for (int i = 0; i < first.size(); i++) {
        char a = first[i], b = second[i];
        if (there.count(a) && there[a] != b) return false;
        if (back.count(b) && back[b] != a) return false;
        there[a] = b;
        back[b] = a;
    }
    return true;
}
""", make, tests="""
one_letter_changes: same_shape("a", "b") == True
all_equal: same_shape("aaa", "zzz") == True
in_a_circle: same_shape("abc", "bca") == True
one_becomes_two_at_the_end: same_shape("abca", "xyzz") == False
two_become_one_at_the_end: same_shape("abcd", "xyzx") == False
digits_and_letters: same_shape("a1a2", "2b2a") == True
the_same_letters_in_other_places: same_shape("abab", "abba") == False
""")

def make(r):
    pattern = word(r, "abc", 2, 5)
    become = dict(zip("abc", r.sample(WORDS, 3)))
    words = [become[c] for c in pattern]
    if r.random() < 0.55: words[r.randrange(len(words))] = r.choice(words + WORDS[:3])
    if r.random() < 0.1: words.append(r.choice(words))
    return pattern, " ".join(words)
M("word-pattern", """
bool follows(string pattern, string text) {
    vector<string> words;
    string word;
    for (char c : text + " ") {
        if (c != ' ') word += c;
        else {
            words.push_back(word);
            word = "";
        }
    }
    if (words.size() != pattern.size()) return false;
    unordered_map<char, string> word_of;
    unordered_map<string, char> letter_of;
    for (int i = 0; i < words.size(); i++) {
        auto [a, new_letter] = word_of.insert({pattern[i], words[i]});
        auto [b, new_word] = letter_of.insert({words[i], pattern[i]});
        if (a->second != words[i] || b->second != pattern[i]) return false;
    }
    return true;
}
""", make, tests="""
all_different: follows("abc", "one two three") == True
all_equal: follows("aaa", "go go go") == True
the_letters_themselves_swapped: follows("abc", "b c a") == True
one_word_starts_like_the_other: follows("aba", "to too to") == True
one_word_missing_at_the_end: follows("abba", "dog cat cat") == False
one_word_too_many_at_the_end: follows("ab", "dog cat dog") == False
the_last_letter_is_new: follows("aab", "dog dog dog") == False
""")

M("group-anagrams", """
vector<vector<string>> group_anagrams(vector<string>& words) {
    unordered_map<string, vector<string>> found;
    for (string& word : words) {
        string letters = word;
        sort(letters.begin(), letters.end());
        found[letters].push_back(word);
    }
    vector<vector<string>> answer;
    for (auto& [letters, group] : found) answer.push_back(group);
    return answer;
}
""", lambda r: ([word(r, "abc" if r.random() < 0.8 else "xyz", 1, 3) for _ in range(r.randint(3, 8))],), ask="groups({})", tests="""
all_together: groups(group_anagrams(["abc", "cab", "bca"])) == [["abc", "bca", "cab"]]
two_empty_texts: groups(group_anagrams(["", "a", ""])) == [["", ""], ["a"]]
the_same_letters_but_more_of_one: groups(group_anagrams(["ab", "aab", "ba"])) == [["aab"], ["ab", "ba"]]
the_same_length_isnt_enough: groups(group_anagrams(["abc", "abd", "bad"])) == [["abc"], ["abd", "bad"]]
two_groups_mixed_up: groups(group_anagrams(["on", "ten", "no", "net"])) == [["net", "ten"], ["no", "on"]]
last_letter_of_the_alphabet: groups(group_anagrams(["az", "za", "zz"])) == [["az", "za"], ["zz"]]
""")

M("happy-number", """
bool is_happy(int number) {
    unordered_set<int> seen;
    while (number != 1 && seen.insert(number).second) {
        int total = 0;
        for (; number; number /= 10) total += (number % 10) * (number % 10);
        number = total;
    }
    return number == 1;
}
""", lambda r: (r.randint(5, 10 ** r.randint(1, 6) + 5),), tests="""
ten: is_happy(10) == True
eleven: is_happy(11) == False
in_the_circle: is_happy(89) == False
eighty_six: is_happy(86) == True
a_thousand: is_happy(1_000) == True
only_nines: is_happy(999) == False
the_biggest_number: is_happy(2_147_483_647) == False
""")

M("contains-duplicate-ii", """
bool nearby_duplicate(vector<int>& numbers, int k) {
    unordered_map<int, int> last;
    for (int i = 0; i < numbers.size(); i++) {
        auto found = last.find(numbers[i]);
        if (found != last.end() && i - found->second <= k) return true;
        last[numbers[i]] = i;
    }
    return false;
}
""", lambda r: (ints(r, 0, 7, 3, 9), r.randint(1, 5)), slow="""
bool nearby_duplicate(vector<int>& numbers, int k) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size() && j <= i + k; j++)
            if (numbers[i] == numbers[j]) return true;
    return false;
}
""", tests="""
exactly_k_apart: nearby_duplicate([5, 6, 5], 2) == True
k_is_longer_than_the_list: nearby_duplicate([1, 2, 1], 100) == True
all_different: nearby_duplicate([1, 2, 3, 4], 3) == False
the_last_two: nearby_duplicate([1, 2, 3, 4, 4], 1) == True
always_too_far: nearby_duplicate([1, 2, 3, 1, 2, 3, 1], 2) == False
negative_numbers: nearby_duplicate([-1, 1, -1], 2) == True
only_the_sign_differs: nearby_duplicate([-1, 1], 1) == False
""", cpp_tests="""
long_list:
  vector<int> numbers = range(0, 400'000);
  assert(nearby_duplicate(numbers, 400'000) == false);
""")

M("longest-consecutive-sequence", """
int longest_run(vector<int>& numbers) {
    unordered_set<int> there(numbers.begin(), numbers.end());
    int best = 0;
    for (int n : there) {
        if (there.count(n - 1)) continue;
        int end = n;
        while (there.count(end)) end++;
        best = max(best, end - n);
    }
    return best;
}
""", lambda r: (ints(r, -5, 12, 3, 12),), slow="""
int longest_run(vector<int>& numbers) {
    unordered_set<int> there(numbers.begin(), numbers.end());
    int best = 0;
    for (int n : numbers) {
        int end = n;
        while (there.count(end)) end++;
        best = max(best, end - n);
    }
    return best;
}
""", tests="""
all_equal: longest_run([4, 4, 4]) == 1
two_equally_long: longest_run([1, 2, 10, 11]) == 2
the_second_run_is_longer: longest_run([1, 2, 3, 10, 11, 12, 13]) == 4
through_zero: longest_run([1, -1, 0, -2, 2]) == 5
every_other_number: longest_run([2, 4, 6, 8]) == 1
joined_by_the_last_one: longest_run([1, 2, 4, 5, 3]) == 5
big_numbers: longest_run([1_000_000_000, -1_000_000_000, 999_999_999]) == 2
""", cpp_tests="""
long_list:
  vector<int> numbers = range(300'000, 0, -1);
  assert(longest_run(numbers) == 300'000);
""")

M("summary-ranges", """
vector<string> describe(vector<int>& numbers) {
    vector<string> answer;
    int size = numbers.size();
    for (int i = 0; i < size; i++) {
        int start = numbers[i];
        while (i + 1 < size && numbers[i + 1] == numbers[i] + 1) i++;
        answer.push_back(to_string(start) + (numbers[i] == start ? "" : "->" + to_string(numbers[i])));
    }
    return answer;
}
""", lambda r: (sorted(different(r, -8, 15, 2, 12)),), tests="""
two_that_follow: describe([4, 5]) == ["4->5"]
two_that_dont: describe([4, 6]) == ["4", "6"]
one_on_its_own_at_the_start: describe([1, 3, 4]) == ["1", "3->4"]
one_on_its_own_at_the_end: describe([1, 2, 4]) == ["1->2", "4"]
through_zero: describe([-1, 0, 1]) == ["-1->1"]
none_follow: describe([1, 3, 5, 7]) == ["1", "3", "5", "7"]
smallest_and_biggest_numbers: describe([-2_147_483_648, -2_147_483_647, 2_147_483_647]) == ["-2147483648->-2147483647", "2147483647"]
""")

def make(r):
    balloons = []
    for _ in range(r.randint(2, 7)):
        start = r.randint(-5, 20)
        balloons.append([start, start + r.randint(1, 7)])
    return balloons,
M("minimum-number-of-arrows-to-burst-balloons", """
int fewest_arrows(vector<vector<int>>& balloons) {
    sort(balloons.begin(), balloons.end(), [](auto& a, auto& b) { return a[1] < b[1]; });
    int count = 0, at = 0;
    for (auto& balloon : balloons)
        if (!count || balloon[0] > at) {
            count++;
            at = balloon[1];
        }
    return count;
}
""", make, tests="""
two_apart: fewest_arrows([[1, 2], [3, 4]]) == 2
two_touching_in_one_point: fewest_arrows([[3, 4], [1, 3]]) == 1
all_share_one_point: fewest_arrows([[1, 5], [5, 9], [2, 8], [4, 6]]) == 1
a_big_one_over_three: fewest_arrows([[1, 20], [2, 3], [5, 6], [8, 9]]) == 3
steps_that_overlap: fewest_arrows([[1, 4], [3, 6], [5, 8], [7, 10]]) == 2
smallest_and_biggest_numbers: fewest_arrows([[-2_147_483_648, -2_147_483_647], [2_147_483_646, 2_147_483_647]]) == 2
""")

def make(r):
    names = [r.choice(["..", "..", ".", "...", "", "a", "b", "home", "user", "x.y"]) for _ in range(r.randint(2, 7))]
    return "/" + "/".join(names) + r.choice(["", "/"]),
M("simplify-path", """
string simplify(string path) {
    vector<string> folders;
    string name;
    for (char c : path + "/") {
        if (c != '/') {
            name += c;
            continue;
        }
        if (name == "..") {
            if (!folders.empty()) folders.pop_back();
        } else if (!name.empty() && name != ".") {
            folders.push_back(name);
        }
        name = "";
    }
    string answer;
    for (string& folder : folders) answer += "/" + folder;
    return answer.empty() ? "/" : answer;
}
""", make, tests="""
up_too_often: simplify("/a/../../b") == "/b"
up_without_a_slash_at_the_end: simplify("/a/b/..") == "/a"
all_the_way_up: simplify("/a/b/../..") == "/"
only_one_dot: simplify("/.") == "/"
only_three_dots: simplify("/...") == "/..."
only_slashes: simplify("////") == "/"
dots_at_the_end_of_a_name: simplify("/a../b.") == "/a../b."
everything_at_once: simplify("/a//b////c/d//././/..") == "/a/b/c"
""")
