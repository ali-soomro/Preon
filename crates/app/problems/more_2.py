# The C++ side and the random tests of source_2.py. See M in build.py for the format.
from build import M, ints, different, word, table, shape, search_tree

def make(r):
    starts = ints(r, 0, 30, 2, 7)
    return [[start, start + r.randint(0, 8)] for start in starts],
M("merge-intervals", """
vector<vector<int>> merge(vector<vector<int>>& intervals) {
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> answer;
    for (auto& interval : intervals) {
        if (!answer.empty() && interval[0] <= answer.back()[1]) answer.back()[1] = max(answer.back()[1], interval[1]);
        else answer.push_back(interval);
    }
    return answer;
}
""", make, tests="""
exactly_the_same: merge([[2, 5], [2, 5]]) == [[2, 5]]
same_start: merge([[1, 2], [1, 7], [1, 4]]) == [[1, 7]]
last_one_joins_all: merge([[1, 2], [5, 6], [9, 10], [2, 9]]) == [[1, 10]]
points: merge([[4, 4], [2, 2], [4, 4], [3, 3]]) == [[2, 2], [3, 3], [4, 4]]
negative_numbers: merge([[-1, 3], [-10, -5], [-6, -2]]) == [[-10, -2], [-1, 3]]
""")

def make(r):
    values = different(r, 0, 30, 3, 11)
    a, b = r.sample(values, 2)
    items = ", ".join(map(str, shape(r, values)))
    return f"common_value([{items}], {a}, {b})"
M("lowest-common-ancestor-of-a-binary-tree", """
TreeNode* common_ancestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    if (!root || root == p || root == q) return root;
    TreeNode* left = common_ancestor(root->left, p, q);
    TreeNode* right = common_ancestor(root->right, p, q);
    if (left && right) return root;
    return left ? left : right;
}
""", make, python="""
def common_value(items, p, q):
    # The value of the answer for the nodes with these two values.
    root = tree(*items)
    found = common_ancestor(root, find(root, p), find(root, q))
    assert found and find(root, found.val) is found
    return found.val
""", helpers="""
// The value of the answer for the nodes with these two values.
int common_value(const vector<optional<int>>& items, int p, int q) {
    TreeNode* root = tree(items);
    TreeNode* found = common_ancestor(root, find(root, p), find(root, q));
    assert(found && find(root, found->val) == found);
    return found->val;
}
""", tests="""
second_is_above_the_first: common_value([1, 2, 3, 4], 4, 2) == 2
in_a_row: common_value([1, None, 2, None, 3, None, 4], 4, 3) == 3
far_apart: common_value([1, 2, 3, 4, None, None, 5, 6, None, None, 7], 6, 7) == 1
not_a_search_tree: common_value([1, 9, 2, 8, 3], 3, 8) == 9
""")

def make(r):
    calls, time = [], 0
    for _ in range(r.randint(8, 13)):
        if not time or r.random() < 0.45:
            time += r.randint(1, 4)
            calls.append(("set", r.choice("ab"), r.choice(["red", "blue", "green", "pink", "grey"]), time))
        else:
            calls.append(("get", r.choice("aab"), r.randint(0, time + 2)))
    return calls if sum(call[0] == "get" for call in calls) > 2 else None
M("time-based-key-value-store", """
class TimeMap {
public:
    void set(string key, string value, int time) { items[key].push_back({time, value}); }
    string get(string key, int time) {
        auto found = items.find(key);
        if (found == items.end()) return "";
        auto& values = found->second;
        auto after = upper_bound(values.begin(), values.end(), time, [](int time, auto& item) { return time < item.first; });
        return after == values.begin() ? "" : prev(after)->second;
    }
private:
    unordered_map<string, vector<pair<int, string>>> items;
};
""", make, name="store", slow="""
class TimeMap {
public:
    void set(string key, string value, int time) { items[key].push_back({time, value}); }
    string get(string key, int time) {
        string found;
        for (auto& [t, value] : items[key])
            if (t <= time) found = value;
        return found;
    }
private:
    unordered_map<string, vector<pair<int, string>>> items;
};
""", starter="""
class TimeMap {
public:
    TimeMap() {
        
    }

    void set(string key, string value, int time) {
        
    }

    string get(string key, int time) {
        
    }
};
""", tests="""
between_many:
  store = TimeMap()
  store.set("a", "one", 10)
  store.set("a", "two", 20)
  store.set("a", "three", 30)
  store.set("a", "four", 40)
  assert store.get("a", 9) == ""
  assert store.get("a", 10) == "one"
  assert store.get("a", 19) == "one"
  assert store.get("a", 29) == "two"
  assert store.get("a", 30) == "three"
  assert store.get("a", 1_000_000) == "four"
back_to_an_old_value:
  store = TimeMap()
  store.set("a", "on", 1)
  store.set("a", "off", 2)
  store.set("a", "on", 3)
  assert store.get("a", 2) == "off"
  assert store.get("a", 3) == "on"
  assert store.get("a", 1) == "on"
same_time_for_two_keys:
  store = TimeMap()
  store.set("a", "x", 5)
  store.set("b", "y", 5)
  assert store.get("a", 5) == "x"
  assert store.get("b", 5) == "y"
longer_keys:
  store = TimeMap()
  store.set("ab", "x", 1)
  assert store.get("a", 1) == ""
  assert store.get("ab", 1) == "x"
""", cpp_tests="""
quick:
  TimeMap store;
  for (int time = 1; time <= 200'000; time++) store.set("a", to_string(time), time * 2);
  for (int time = 1; time <= 200'000; time++) assert(store.get("a", time * 2 + 1) == to_string(time));
any_letters:
  TimeMap store;
  store.set("a", "é", 1);
  assert(store.get("a", 1) == "é");
""")

def make(r):
    text, letters = word(r, "ABCD"[:r.randint(2, 4)], 4, 14), word(r, "ABCD", 1, 4)
    fits = lambda piece: all(piece.count(c) >= letters.count(c) for c in letters)
    for size in range(1, len(text) + 1):
        found = sum(fits(text[i:i + size]) for i in range(len(text) - size + 1))
        if found: return (text, letters) if found == 1 else None
    return text, letters
M("minimum-window-substring", """
string smallest_window(string text, string letters) {
    int need[256] = {}, missing = letters.size(), start = 0, best = 0, size = INT_MAX;
    for (unsigned char c : letters) need[c]++;
    for (int end = 0; end < text.size(); end++) {
        if (need[(unsigned char)text[end]]-- > 0) missing--;
        while (!missing) {
            if (end - start + 1 < size) {
                best = start;
                size = end - start + 1;
            }
            if (++need[(unsigned char)text[start++]] > 0) missing++;
        }
    }
    return size == INT_MAX ? "" : text.substr(best, size);
}
""", make, slow="""
string smallest_window(string text, string letters) {
    string best;
    for (int i = 0; i < text.size(); i++) {
        int need[256] = {}, missing = letters.size();
        for (unsigned char c : letters) need[c]++;
        for (int j = i; j < text.size(); j++) {
            if (need[(unsigned char)text[j]]-- > 0) missing--;
            if (missing) continue;
            if (best.empty() || j - i + 1 < best.size()) best = text.substr(i, j - i + 1);
            break;
        }
    }
    return best;
}
""", tests="""
at_the_end: smallest_window("aaaxxbaac", "abc") == "baac"
one_letter_missing: smallest_window("abab", "abc") == ""
capitals_differ: smallest_window("aAbB", "AB") == "AbB"
order_doesnt_matter: smallest_window("xxcbaxx", "abc") == "cba"
three_times: smallest_window("abaabaaab", "aaa") == "aaa"
extra_letters_inside: smallest_window("axxbxa", "ba") == "bxa"
""", cpp_tests="""
long_text:
  string text = string(200'000, 'a') + "b" + string(200'000, 'c');
  assert(smallest_window(text, "abc") == "abc");
""")

def make(r):
    return f"round_trip({', '.join(map(str, shape(r, ints(r, -120, 120, 2, 10))))})"
M("serialize-and-deserialize-binary-tree", """
string serialize(TreeNode* root) {
    if (!root) return "#,";
    return to_string(root->val) + "," + serialize(root->left) + serialize(root->right);
}

TreeNode* build(const string& text, size_t& at) {
    size_t comma = text.find(',', at);
    string item = text.substr(at, comma - at);
    at = comma + 1;
    if (item == "#") return nullptr;
    TreeNode* node = new TreeNode(stoi(item));
    node->left = build(text, at);
    node->right = build(text, at);
    return node;
}

TreeNode* deserialize(string text) {
    size_t at = 0;
    return build(text, at);
}
""", make, starter="""
string serialize(TreeNode* root) {
    
}

// Return the root of the tree.
TreeNode* deserialize(string text) {
    
}
""", helpers="""
void round_trip(const vector<optional<int>>& items) {
    string text = serialize(tree(items)), other = serialize(tree({3, null, 5}));
    assert(level_order(deserialize(text)) == items);
    assert((level_order(deserialize(other)) == vector<optional<int>>{3, null, 5}));
    // The same text again gives the same tree.
    assert(level_order(deserialize(text)) == items);
}

// Not from a header, because an answer can have a variable with a name that's in there. And not
// with int, because an answer can change what that means.
extern "C" signed fork(), waitpid(signed, signed*, signed);

// The text comes from another program, so nothing else that you keep is there.
string serialized_elsewhere(const vector<optional<int>>& items) {
    FILE* file = tmpfile();
    int child = fork();
    if (child == 0) {
        string text = serialize(tree(items));
        fwrite(text.data(), 1, text.size(), file);
        fflush(file);
        _Exit(0);
    }
    waitpid(child, nullptr, 0);
    rewind(file);
    string text;
    for (int letter; (letter = fgetc(file)) != EOF;) text += char(letter);
    fclose(file);
    return text;
}
""", tests="""
biggest_and_smallest_numbers: round_trip(0, 2_147_483_647, -2_147_483_648)
only_right: round_trip(1, None, 2, None, 3, None, 4)
zigzag: round_trip(1, 2, None, None, 3, 4, None, None, 5)
gap_in_the_middle: round_trip(1, 2, 3, 4, None, None, 5)
digits_that_could_run_together: round_trip(1, 11, 111, 1111, 11, 1)
many_nodes: round_trip(*range(1_000))
""", cpp_tests="""
many_nodes:
  vector<int> items = range(0, 1'000);
  round_trip(vector<optional<int>>(items.begin(), items.end()));
text_is_enough:
  string text = serialized_elsewhere({123'456, -234'567, null, 345'678});
  assert((level_order(deserialize(text)) == vector<optional<int>>{123'456, -234'567, null, 345'678}));
""", wrong=["""
unordered_map<string, TreeNode*> kept;

string serialize(TreeNode* root) {
    string text = to_string(kept.size());
    kept[text] = root;
    return text;
}

TreeNode* deserialize(string text) {
    return kept[text];
}
""", """
string serialize(TreeNode* root) {
    if (!root) return "#,";
    return to_string(root->val) + "," + serialize(root->left) + serialize(root->right);
}

TreeNode* deserialize(string text) {
    static size_t at = 0;
    size_t comma = text.find(',', at);
    string item = text.substr(at, comma - at);
    at = comma + 1;
    if (item == "#") return nullptr;
    TreeNode* node = new TreeNode(stoi(item));
    node->left = deserialize(text);
    node->right = deserialize(text);
    return node;
}
"""], right=["""
int position = 0;

string serialize(TreeNode* root) {
    if (!root) return "#,";
    return to_string(root->val) + "," + serialize(root->left) + serialize(root->right);
}

TreeNode* build(const string& text) {
    size_t comma = text.find(',', position);
    string item = text.substr(position, comma - position);
    position = comma + 1;
    if (item == "#") return nullptr;
    TreeNode* node = new TreeNode(stoi(item));
    node->left = build(text);
    node->right = build(text);
    return node;
}

TreeNode* deserialize(string text) {
    position = 0;
    return build(text);
}

#define int long long
#define test(x) assert(x)
#define tests for (int t = 0; t < 10; t++)
"""])

M("trapping-rain-water", """
int water(vector<int>& heights) {
    int low = 0, high = heights.size() - 1, left = 0, right = 0, total = 0;
    while (low < high) {
        if (heights[low] < heights[high]) {
            left = max(left, heights[low]);
            total += left - heights[low++];
        } else {
            right = max(right, heights[high]);
            total += right - heights[high--];
        }
    }
    return total;
}
""", lambda r: (ints(r, 0, 7, 3, 12),), slow="""
int water(vector<int>& heights) {
    int total = 0;
    for (int i = 0; i < heights.size(); i++) {
        int left = 0, right = 0;
        for (int j = 0; j <= i; j++) left = max(left, heights[j]);
        for (int j = i; j < heights.size(); j++) right = max(right, heights[j]);
        total += min(left, right) - heights[i];
    }
    return total;
}
""", tests="""
only_down: water([3, 2, 1]) == 0
one_wall: water([5]) == 0
two_walls: water([5, 5]) == 0
a_hill: water([1, 3, 1]) == 0
smaller_walls_under_water: water([5, 1, 3, 1, 5]) == 10
steps_inside: water([5, 2, 1, 2, 4]) == 7
highest_in_the_middle: water([2, 0, 5, 0, 3]) == 5
""", cpp_tests="""
long_wall:
  vector<int> heights = joined(joined({1'000}, vector<int>(299'998, 0)), {1});
  assert(water(heights) == 299'998);
""")

def make(r):
    calls = []
    for _ in range(r.randint(4, 7)):
        calls.append(("add", r.randint(-20, 40)))
        if r.random() < 0.75: calls.append(("find_median",))
    return calls + [("find_median",)] if calls[-1][0] == "add" else calls
M("find-median-from-data-stream", """
class MedianFinder {
public:
    void add(int number) {
        low.push(number);
        high.push(low.top());
        low.pop();
        if (high.size() > low.size()) {
            low.push(high.top());
            high.pop();
        }
    }
    double find_median() {
        return low.size() > high.size() ? low.top() : low.top() / 2.0 + high.top() / 2.0;
    }
private:
    priority_queue<int> low;
    priority_queue<int, vector<int>, greater<int>> high;
};
""", make, name="finder", slow="""
class MedianFinder {
public:
    void add(int number) { items.push_back(number); }
    double find_median() {
        vector<int> sorted = items;
        sort(sorted.begin(), sorted.end());
        int middle = sorted.size() / 2;
        return sorted.size() % 2 ? sorted[middle] : sorted[middle - 1] / 2.0 + sorted[middle] / 2.0;
    }
private:
    vector<int> items;
};
""", starter="""
class MedianFinder {
public:
    MedianFinder() {
        
    }

    void add(int number) {
        
    }

    double find_median() {
        
    }
};
""", tests="""
one_number:
  finder = MedianFinder()
  finder.add(-7)
  assert finder.find_median() == -7
asking_twice:
  finder = MedianFinder()
  finder.add(4)
  finder.add(9)
  assert finder.find_median() == 6.5
  assert finder.find_median() == 6.5
  finder.add(5)
  assert finder.find_median() == 5
falling:
  finder = MedianFinder()
  finder.add(9)
  finder.add(7)
  assert finder.find_median() == 8
  finder.add(4)
  assert finder.find_median() == 7
  finder.add(2)
  assert finder.find_median() == 5.5
around_zero:
  finder = MedianFinder()
  finder.add(-2)
  finder.add(1)
  assert finder.find_median() == -0.5
  finder.add(0)
  assert finder.find_median() == 0
""", cpp_tests="""
not_in_order:
  MedianFinder finder;
  finder.add(5);
  assert(finder.find_median() == 5.0);
  finder.add(15);
  assert(finder.find_median() == 10.0);
  finder.add(1);
  assert(finder.find_median() == 5.0);
  finder.add(3);
  assert(finder.find_median() == 4.0);
quick:
  MedianFinder finder;
  for (int i = 0; i < 100'000; i++) {
      finder.add(i * 7919LL % 100'000);
      finder.find_median();
  }
  assert(finder.find_median() == 49'999.5);
""")

def make(r):
    winner, others = r.randint(-9, 20), ints(r, -9, 20, 0, 6)
    numbers = others + [winner] * (len(others) + r.randint(1, 2))
    r.shuffle(numbers)
    return numbers,
M("majority-element", """
int majority(vector<int>& numbers) {
    int candidate = 0, votes = 0;
    for (int n : numbers) {
        if (votes == 0) candidate = n;
        votes += n == candidate ? 1 : -1;
    }
    return candidate;
}
""", make, tests="""
two_equal: majority([6, 6]) == 6
all_equal: majority([5, 5, 5, 5]) == 5
others_first: majority([1, 2, 3, 9, 9, 9, 9]) == 9
taking_turns: majority([7, 1, 7, 2, 7]) == 7
not_the_biggest: majority([100, 2, 2]) == 2
big_numbers: majority([-1_000_000_000, 1_000_000_000, -1_000_000_000]) == -1_000_000_000
""")

M("add-binary", """
string add_binary(string first, string second) {
    string answer;
    int carry = 0;
    for (int i = first.size() - 1, j = second.size() - 1; i >= 0 || j >= 0 || carry; i--, j--) {
        if (i >= 0) carry += first[i] - '0';
        if (j >= 0) carry += second[j] - '0';
        answer += '0' + carry % 2;
        carry /= 2;
    }
    reverse(answer.begin(), answer.end());
    return answer;
}
""", lambda r: tuple(bin(r.randrange(2 ** r.randint(1, 12)))[2:] for _ in range(2)), tests="""
zero_and_something: add_binary("0", "101") == "101"
one_and_one: add_binary("1", "1") == "10"
nothing_to_carry: add_binary("1010", "101") == "1111"
carrying_stops_halfway: add_binary("10011", "1") == "10100"
both_long: add_binary("1" * 200, "1" * 200) == "1" * 200 + "0"
""")

M("diameter-of-binary-tree", """
int height(TreeNode* node, int& best) {
    if (!node) return 0;
    int left = height(node->left, best), right = height(node->right, best);
    best = max(best, left + right);
    return max(left, right) + 1;
}

int diameter(TreeNode* root) {
    int best = 0;
    height(root, best);
    return best;
}
""", lambda r: (shape(r, ints(r, 0, 9, 3, 14)),), tests="""
only_right: diameter(tree(1, None, 2, None, 3)) == 2
three_nodes: diameter(tree(1, 2, 3)) == 2
full: diameter(tree(1, 2, 3, 4, 5, 6, 7)) == 4
equal_values: diameter(tree(1, 1, 1, 1)) == 3
long_arm_and_short_arm: diameter(tree(1, 2, 3, 4, None, None, None, 5)) == 4
""", wrong=["""
int best = 0;

int height(TreeNode* node) {
    if (!node) return 0;
    int left = height(node->left), right = height(node->right);
    best = max(best, left + right);
    return max(left, right) + 1;
}

int diameter(TreeNode* root) {
    height(root);
    return best;
}
"""])

M("middle-of-the-linked-list", """
ListNode* middle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;
}
""", lambda r: (ints(r, -20, 20, 1, 12),), tests="""
three_nodes: values(middle(linked(1, 2, 3))) == [2, 3]
four_nodes: values(middle(linked(1, 2, 3, 4))) == [3, 4]
equal_values: values(middle(linked(5, 5, 5, 5, 5))) == [5, 5, 5]
many_nodes: values(middle(linked(*range(1_001)))) == list(range(500, 1_001))
many_nodes_even: values(middle(linked(*range(1_000)))) == list(range(500, 1_000))
""")

def make(r):
    accounts = []
    for _ in range(r.randint(2, 6)):
        name = r.choice(["Ann", "Ann", "Bob"])
        accounts.append([name] + [f"{name[0].lower()}{r.randint(1, 7)}@x" for _ in range(r.randint(1, 3))])
    return accounts,
M("accounts-merge", """
int first_of(vector<int>& leader, int i) {
    while (leader[i] != i) i = leader[i] = leader[leader[i]];
    return i;
}

vector<vector<string>> merge_accounts(vector<vector<string>>& accounts) {
    vector<int> leader;
    unordered_map<string, int> owner;
    for (int i = 0; i < accounts.size(); i++) {
        leader.push_back(i);
        for (int j = 1; j < accounts[i].size(); j++) {
            int other = owner.try_emplace(accounts[i][j], i).first->second;
            leader[first_of(leader, i)] = first_of(leader, other);
        }
    }
    vector<vector<string>> emails(accounts.size()), answer;
    for (auto& [email, i] : owner) emails[first_of(leader, i)].push_back(email);
    for (int i = 0; i < accounts.size(); i++) {
        if (leader[i] != i) continue;
        sort(emails[i].begin(), emails[i].end());
        emails[i].insert(emails[i].begin(), accounts[i][0]);
        answer.push_back(emails[i]);
    }
    return answer;
}
""", make, ask="sorted({})", tests="""
one_account: merge_accounts([["A", "z@x", "b@x"]]) == [["A", "b@x", "z@x"]]
exactly_the_same: merge_accounts([["A", "a@x", "b@x"], ["A", "b@x", "a@x"]]) == [["A", "a@x", "b@x"]]
same_name_two_people: sorted(merge_accounts([["A", "2@x"], ["A", "1@x"]])) == [["A", "1@x"], ["A", "2@x"]]
a_chain: merge_accounts([["A", "1@x", "2@x"], ["A", "2@x", "3@x"], ["A", "3@x", "4@x"], ["A", "4@x", "5@x"]]) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]
name_looks_like_an_address: sorted(merge_accounts([["a@x", "b@x"], ["c", "a@x"]])) == [["a@x", "b@x"], ["c", "a@x"]]
""", wrong=["""
#include <set>
unordered_map<string, string> parent, owner;

string first_of(string email) {
    return parent[email] == email ? email : parent[email] = first_of(parent[email]);
}

vector<vector<string>> merge_accounts(vector<vector<string>>& accounts) {
    for (auto& account : accounts)
        for (int j = 1; j < account.size(); j++) {
            if (!parent.count(account[j])) parent[account[j]] = account[j];
            owner[account[j]] = account[0];
            parent[first_of(account[j])] = first_of(account[1]);
        }
    unordered_map<string, set<string>> emails;
    for (auto& account : accounts)
        for (int j = 1; j < account.size(); j++) emails[first_of(account[j])].insert(account[j]);
    vector<vector<string>> answer;
    for (auto& [first, group] : emails) {
        answer.push_back({owner[first]});
        answer.back().insert(answer.back().end(), group.begin(), group.end());
    }
    return answer;
}
"""])

M("sort-colors", """
void sort_colors(vector<int>& colors) {
    int low = 0, i = 0, high = colors.size() - 1;
    while (i <= high) {
        if (colors[i] == 0) swap(colors[low++], colors[i++]);
        else if (colors[i] == 2) swap(colors[i], colors[high--]);
        else i++;
    }
}
""", lambda r: (ints(r, 0, 2, 3, 12),), ask="after({args})", helpers="""
vector<int> after(vector<int> colors) {
    sort_colors(colors);
    return colors;
}
""", tests="""
only_the_ends_are_wrong: after([2, 1, 1, 1, 0]) == [0, 1, 1, 1, 2]
no_zeros: after([2, 1, 2, 1]) == [1, 1, 2, 2]
no_ones: after([2, 0, 0, 2, 0]) == [0, 0, 0, 2, 2]
twos_at_the_start: after([2, 2, 2, 0]) == [0, 2, 2, 2]
last_one_is_wrong: after([0, 1, 2, 0]) == [0, 0, 1, 2]
""")

def make(r):
    words = list(dict.fromkeys(word(r, "abc", 1, 3) for _ in range(r.randint(2, 5))))
    text = [c for _ in range(r.randint(2, 5)) for c in r.choice(words)]
    if r.random() < 0.6: text[r.randrange(len(text))] = r.choice("abc")
    return "".join(text), words
M("word-break", """
bool can_split(string text, vector<string>& words) {
    vector<bool> fine(text.size() + 1);
    fine[0] = true;
    for (int end = 1; end <= text.size(); end++)
        for (string& word : words) {
            int start = end - (int)word.size();
            if (start >= 0 && fine[start] && text.compare(start, word.size(), word) == 0) fine[end] = true;
        }
    return fine[text.size()];
}
""", make, slow="""
bool can_split(string text, vector<string>& words) {
    if (text.empty()) return true;
    for (string& word : words)
        if (text.starts_with(word) && can_split(text.substr(word.size()), words)) return true;
    return false;
}
""", tests="""
one_word: can_split("a", ["a"]) == True
word_is_longer_than_the_text: can_split("ab", ["abc"]) == False
only_the_start_fits: can_split("catsx", ["cat", "cats", "s"]) == False
only_the_end_fits: can_split("xcat", ["cat"]) == False
pieces_overlap: can_split("abc", ["ab", "bc"]) == False
the_first_text_with_a_shorter_word: can_split("leetcode", ["leet", "cod"]) == False
same_word_again_and_again: can_split("abababab", ["ab"]) == True
""", wrong=["""
unordered_set<string> dict;

bool can_split(string text, vector<string>& words) {
    for (string& word : words) dict.insert(word);
    vector<bool> fine(text.size() + 1);
    fine[0] = true;
    for (int end = 1; end <= text.size(); end++)
        for (int start = 0; start < end; start++)
            if (fine[start] && dict.count(text.substr(start, end - start))) fine[end] = true;
    return fine[text.size()];
}
""", """
unordered_map<string, bool> memo;

bool can_split(string text, vector<string>& words) {
    if (text.empty()) return true;
    if (memo.count(text)) return memo[text];
    for (string& word : words)
        if (text.starts_with(word) && can_split(text.substr(word.size()), words)) return memo[text] = true;
    return memo[text] = false;
}
"""])

M("partition-equal-subset-sum", """
bool can_partition(vector<int>& numbers) {
    int total = 0;
    for (int n : numbers) total += n;
    if (total % 2) return false;
    vector<bool> can(total / 2 + 1);
    can[0] = true;
    for (int n : numbers)
        for (int sum = total / 2; sum >= n; sum--)
            if (can[sum - n]) can[sum] = true;
    return can[total / 2];
}
""", lambda r: (ints(r, 1, 15, 3, 8),), slow="""
bool go(vector<int>& numbers, int i, int left) {
    if (i == numbers.size()) return left == 0;
    return go(numbers, i + 1, left + numbers[i]) || go(numbers, i + 1, left - numbers[i]);
}

bool can_partition(vector<int>& numbers) {
    return go(numbers, 0, 0);
}
""", tests="""
two_different: can_partition([1, 3]) == False
one_against_all: can_partition([10, 1, 2, 3, 4]) == True
one_is_too_big: can_partition([20, 1, 2, 3]) == False
a_number_only_counts_once: can_partition([1, 2, 5]) == False
only_even_numbers: can_partition([2, 4, 4]) == False
odd_count_of_equal_numbers: can_partition([4, 4, 4]) == False
""", wrong=["""
int memo[205][20005];

bool go(vector<int>& numbers, int i, int left) {
    if (left == 0) return true;
    if (left < 0 || i == numbers.size()) return false;
    int& known = memo[i][left];
    if (!known) known = go(numbers, i + 1, left - numbers[i]) || go(numbers, i + 1, left) ? 1 : 2;
    return known == 1;
}

bool can_partition(vector<int>& numbers) {
    int total = 0;
    for (int n : numbers) total += n;
    return total % 2 == 0 && go(numbers, 0, total / 2);
}
"""])

def make(r):
    number = r.choice([r.randint(0, 99), r.randint(0, 99_999), r.randint(2 ** 31 - 3, 2 ** 31 + 3), r.randint(10 ** 10, 10 ** 13)])
    return " " * r.choice([0, 0, 1, 3]) + r.choice(["", "", "+", "-", "-", "--", "x", "- "]) + "0" * r.choice([0, 0, 2]) + str(number) + r.choice(["", "", " 7", "-3", ".5", "abc", "+"]),
M("string-to-integer-atoi", """
int to_integer(string text) {
    int i = 0, sign = 1;
    long long number = 0;
    while (i < text.size() && text[i] == ' ') i++;
    if (i < text.size() && (text[i] == '+' || text[i] == '-')) sign = text[i++] == '-' ? -1 : 1;
    for (; i < text.size() && isdigit(text[i]); i++) number = min(number * 10 + (text[i] - '0'), 1LL << 31);
    return clamp<long long>(sign * number, INT_MIN, INT_MAX);
}
""", make, tests="""
biggest_that_fits: to_integer("2147483647") == 2147483647
smallest_that_fits: to_integer("-2147483648") == -2147483648
just_too_small: to_integer("-2147483649") == -2147483648
very_many_digits: to_integer("-" + "9" * 100) == -2147483648
not_a_whole_number: to_integer("3.99") == 3
letters_after_the_spaces: to_integer("  a1") == 0
zero: to_integer("0") == 0
""")

M("spiral-matrix", """
vector<int> spiral(vector<vector<int>>& grid) {
    vector<int> answer;
    int top = 0, left = 0, bottom = grid.size() - 1, right = grid[0].size() - 1;
    while (top <= bottom && left <= right) {
        for (int c = left; c <= right; c++) answer.push_back(grid[top][c]);
        top++;
        for (int r = top; r <= bottom; r++) answer.push_back(grid[r][right]);
        right--;
        if (top <= bottom)
            for (int c = right; c >= left; c--) answer.push_back(grid[bottom][c]);
        bottom--;
        if (left <= right)
            for (int r = bottom; r >= top; r--) answer.push_back(grid[r][left]);
        left++;
    }
    return answer;
}
""", lambda r: (table(r, range(-9, 31), 5, 5),), tests="""
two_by_two: spiral([[1, 2], [3, 4]]) == [1, 2, 4, 3]
two_rows: spiral([[1, 2, 3, 4], [5, 6, 7, 8]]) == [1, 2, 3, 4, 8, 7, 6, 5]
one_column_left_inside: spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]) == [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
one_row_left_inside: spiral([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]]) == [1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9]
all_equal: spiral([[4, 4], [4, 4], [4, 4]]) == [4, 4, 4, 4, 4, 4]
""")

M("subsets", """
vector<vector<int>> subsets(vector<int>& numbers) {
    vector<vector<int>> answer = {{}};
    for (int n : numbers)
        for (int i = answer.size() - 1; i >= 0; i--) {
            answer.push_back(answer[i]);
            answer.back().push_back(n);
        }
    return answer;
}
""", lambda r: (different(r, -9, 20, 1, 4),), ask="groups({})", tests="""
negative_numbers: groups(subsets([-1, 1])) == [[], [-1], [-1, 1], [1]]
not_in_order: groups(subsets([3, 1, 2])) == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
with_a_zero: groups(subsets([0, 5])) == [[], [0], [0, 5], [5]]
four_numbers: groups(subsets([1, 2, 3, 4])) == [[], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [1, 2, 4], [1, 3], [1, 3, 4], [1, 4], [2], [2, 3], [2, 3, 4], [2, 4], [3], [3, 4], [4]]
""", cpp_tests="""
ten_numbers:
  vector<int> numbers = range(0, 10);
  auto found = groups(subsets(numbers));
  assert(found.size() == 1024);
  assert(unique(found.begin(), found.end()) == found.end());
""", wrong=["""
vector<vector<int>> answer;
vector<int> chosen;

void choose(vector<int>& numbers, int i) {
    if (i == numbers.size()) {
        answer.push_back(chosen);
        return;
    }
    choose(numbers, i + 1);
    chosen.push_back(numbers[i]);
    choose(numbers, i + 1);
    chosen.pop_back();
}

vector<vector<int>> subsets(vector<int>& numbers) {
    choose(numbers, 0);
    return answer;
}
"""])

M("binary-tree-right-side-view", """
void look(TreeNode* node, int level, vector<int>& answer) {
    if (!node) return;
    if (level == answer.size()) answer.push_back(node->val);
    look(node->right, level + 1, answer);
    look(node->left, level + 1, answer);
}

vector<int> right_view(TreeNode* root) {
    vector<int> answer;
    look(root, 0, answer);
    return answer;
}
""", lambda r: (shape(r, ints(r, -9, 20, 2, 11)),), tests="""
one_node: right_view(tree(4)) == [4]
full: right_view(tree(1, 2, 3, 4, 5, 6, 7)) == [1, 3, 7]
equal_values: right_view(tree(1, 1, 1, 1)) == [1, 1, 1]
last_of_the_left_side: right_view(tree(1, 2, 3, 4, 5)) == [1, 3, 5]
negative_numbers: right_view(tree(-1, -2, -3)) == [-1, -3]
""")

def make(r):
    half = word(r, "abc", 1, 4)
    text = word(r, "abcd", 0, 3) + half + r.choice(["", "d"]) + half[::-1] + word(r, "abcd", 0, 3)
    pieces = {text[i:j] for i in range(len(text)) for j in range(i + 1, len(text) + 1) if text[i:j] == text[i:j][::-1]}
    longest = max(map(len, pieces))
    return (text,) if sum(len(piece) == longest for piece in pieces) == 1 else None
M("longest-palindromic-substring", """
string longest_palindrome(string text) {
    int start = 0, size = 0;
    for (int middle = 0; middle < text.size(); middle++)
        for (int right : {middle, middle + 1}) {
            int left = middle, end = right;
            while (left >= 0 && end < text.size() && text[left] == text[end]) {
                left--;
                end++;
            }
            if (end - left - 1 > size) {
                start = left + 1;
                size = end - left - 1;
            }
        }
    return text.substr(start, size);
}
""", make, tests="""
two_equal_letters: longest_palindrome("zz") == "zz"
all_equal: longest_palindrome("aaaaa") == "aaaaa"
at_the_end: longest_palindrome("xyabba") == "abba"
odd_beats_even: longest_palindrome("aabcbd") == "bcb"
even_beats_odd: longest_palindrome("abacddc") == "cddc"
capitals_differ: longest_palindrome("Abba") == "bb"
""", cpp_tests="""
example:
  string found = longest_palindrome("babad");
  assert(found == "bab" || found == "aba");
""")

def make(r):
    words = list(dict.fromkeys(word(r, "abc", 3, 3) for _ in range(r.randint(5, 11))))
    begin, end = word(r, "abc", 3, 3), r.choice(words) if r.random() < 0.9 else word(r, "abc", 3, 3)
    return (begin, end, words) if begin != end else None
M("word-ladder", """
bool one_apart(const string& a, const string& b) {
    int different = 0;
    for (int i = 0; i < a.size(); i++) different += a[i] != b[i];
    return different == 1;
}

int ladder(string begin, string end, vector<string>& words) {
    unordered_set<string> left(words.begin(), words.end());
    vector<string> now = {begin};
    left.erase(begin);
    for (int count = 1; !now.empty(); count++) {
        vector<string> next;
        for (string& word : now) {
            if (word == end) return count;
            for (auto other = left.begin(); other != left.end();) {
                if (one_apart(word, *other)) {
                    next.push_back(*other);
                    other = left.erase(other);
                } else {
                    other++;
                }
            }
        }
        now = next;
    }
    return 0;
}
""", make, tests="""
begin_is_in_the_list_too: ladder("ab", "cd", ["ab", "cb", "cd"]) == 3
only_the_end_in_the_list: ladder("cat", "cot", ["cot"]) == 2
two_letters_at_once: ladder("aa", "bb", ["bb"]) == 0
goes_round_in_circles: ladder("aa", "zz", ["ab", "bb", "ba", "zz"]) == 0
one_away_but_not_in_the_list: ladder("cat", "cot", ["cab", "cob"]) == 0
a_detour_is_needed: ladder("aa", "bb", ["ac", "cc", "bc", "bb"]) == 4
two_routes_of_different_lengths: ladder("aaa", "bbb", ["caa", "cba", "cbb", "baa", "bba", "bbb"]) == 4
""")

def make(r):
    def part(depth):
        tokens = ["-"] if r.random() < 0.25 else []
        for i in range(r.randint(1, 4)):
            if i: tokens.append(r.choice("+-"))
            tokens += ["("] + part(depth - 1) + [")"] if depth and r.random() < 0.4 else [str(r.randint(0, 30))]
        return tokens
    tokens = part(2)
    if not 4 < len(tokens) < 25: return None
    space = r.choice([0, 0.3, 1])
    return "".join(token + " " * (r.random() < space) for token in tokens),
M("basic-calculator", """
int calculate(string text) {
    int total = 0, sign = 1, number = 0;
    vector<pair<int, int>> outside;
    for (char c : text + "+") {
        if (isdigit(c)) {
            number = number * 10 + (c - '0');
        } else if (c == '+' || c == '-') {
            total += sign * number;
            number = 0;
            sign = c == '+' ? 1 : -1;
        } else if (c == '(') {
            outside.push_back({total, sign});
            total = 0;
            sign = 1;
        } else if (c == ')') {
            total += sign * number;
            number = 0;
            auto [before, s] = outside.back();
            outside.pop_back();
            total = before + s * total;
        }
    }
    return total;
}
""", make, tests="""
number_in_brackets: calculate("((7))") == 7
minus_inside_a_bracket: calculate("4+(-3)") == 1
two_brackets_after_a_minus: calculate("1-(2-3)-(4-5)") == 3
minus_a_minus_bracket: calculate("-(-(5))") == 5
spaces_around_everything: calculate(" ( 12 - 2 ) - 3 ") == 7
order_matters: calculate("10-4-3") == 3
zero: calculate("0") == 0
""")

def make(r):
    count = r.randint(2, 7)
    starts = ints(r, 1, 15, count, count)
    return starts, [start + r.randint(1, 6) for start in starts], ints(r, 1, 40, count, count)
M("maximum-profit-in-job-scheduling", """
int best_profit(vector<int>& starts, vector<int>& ends, vector<int>& profits) {
    vector<int> order;
    for (int i = 0; i < starts.size(); i++) order.push_back(i);
    sort(order.begin(), order.end(), [&](int a, int b) { return ends[a] < ends[b]; });
    // The most you can have earned by each of these times.
    vector<pair<int, int>> best = {{0, 0}};
    for (int i : order) {
        auto before = prev(upper_bound(best.begin(), best.end(), pair{starts[i], INT_MAX}));
        int total = before->second + profits[i];
        if (total > best.back().second) best.push_back({ends[i], total});
    }
    return best.back().second;
}
""", make, slow="""
int go(vector<int>& starts, vector<int>& ends, vector<int>& profits, vector<int>& order, int i, int free) {
    if (i == order.size()) return 0;
    int skip = go(starts, ends, profits, order, i + 1, free), job = order[i];
    if (starts[job] < free) return skip;
    return max(skip, go(starts, ends, profits, order, i + 1, ends[job]) + profits[job]);
}

int best_profit(vector<int>& starts, vector<int>& ends, vector<int>& profits) {
    vector<int> order;
    for (int i = 0; i < starts.size(); i++) order.push_back(i);
    sort(order.begin(), order.end(), [&](int a, int b) { return starts[a] < starts[b]; });
    return go(starts, ends, profits, order, 0, 0);
}
""", tests="""
one_after_another: best_profit([1, 2, 3], [2, 3, 4], [5, 5, 5]) == 15
one_long_job_is_best: best_profit([1, 1, 3, 5], [7, 3, 5, 7], [20, 6, 6, 6]) == 20
short_ones_are_best: best_profit([1, 1, 3, 5], [7, 3, 5, 7], [17, 6, 6, 6]) == 18
same_times: best_profit([2, 2, 2], [4, 4, 4], [3, 9, 5]) == 9
the_middle_one_is_best: best_profit([1, 3, 5], [4, 6, 8], [3, 10, 4]) == 10
long_breaks: best_profit([900, 1, 400], [1_000, 5, 500], [1, 2, 3]) == 6
""", cpp_tests="""
many_jobs:
  vector<int> starts = range(0, 400), ends = range(2, 402), profits(400, 1);
  assert(best_profit(starts, ends, profits) == 200);
""")

def make(r):
    lists = [sorted(ints(r, -15, 30, 0, 5)) for _ in range(r.randint(1, 5))]
    return f"merged({lists!r})"
M("merge-k-sorted-lists", """
ListNode* merge_all(vector<ListNode*>& lists) {
    auto later = [](ListNode* a, ListNode* b) { return a->val > b->val; };
    priority_queue<ListNode*, vector<ListNode*>, decltype(later)> waiting(later);
    for (ListNode* list : lists)
        if (list) waiting.push(list);
    ListNode start;
    ListNode* end = &start;
    while (!waiting.empty()) {
        end = end->next = waiting.top();
        waiting.pop();
        if (end->next) waiting.push(end->next);
    }
    return start.next;
}
""", make, python="""
def merged(lists):
    # merged([[1, 4], [2]]) joins 1 -> 4 and 2, and returns the values.
    return values(merge_all([linked(*items) for items in lists]))
""", helpers="""
// merged({{1, 4}, {2}}) joins 1 -> 4 and 2, and returns the values.
vector<int> merged(const vector<vector<int>>& lists) {
    vector<ListNode*> heads;
    for (auto& items : lists) heads.push_back(linked(items));
    return values(merge_all(heads));
}
""", tests="""
all_equal: merged([[1, 1], [1], [1, 1]]) == [1, 1, 1, 1, 1]
one_after_the_other: merged([[1, 2], [3, 4], [5, 6]]) == [1, 2, 3, 4, 5, 6]
last_list_is_smallest: merged([[7, 8], [4, 5], [1]]) == [1, 4, 5, 7, 8]
very_different_lengths: merged([[5], [1, 2, 3, 4, 6, 7, 8], [0]]) == [0, 1, 2, 3, 4, 5, 6, 7, 8]
first_is_empty: merged([[], [1, 3], [2]]) == [1, 2, 3]
last_is_empty: merged([[2], [1, 3], []]) == [1, 2, 3]
""", cpp_tests="""
example:
  assert((merged({{1, 4, 5}, {1, 3, 4}, {2, 6}}) == vector<int>{1, 1, 2, 3, 4, 4, 5, 6}));
one_list:
  vector<ListNode*> lists = {linked({7, 8})};
  assert(values(merge_all(lists)) == vector<int>{7, 8});
nothing_in_them:
  vector<ListNode*> lists = {nullptr, linked({3})}, one = {nullptr}, none;
  assert(values(merge_all(lists)) == vector<int>{3});
  assert(merge_all(one) == nullptr);
  assert(merge_all(none) == nullptr);
some_are_empty:
  vector<ListNode*> lists = {nullptr, linked({2}), nullptr, linked({1})};
  assert(values(merge_all(lists)) == vector<int>{1, 2});
many_lists:
  vector<ListNode*> lists;
  for (int i = 0; i < 250; i++) lists.push_back(linked({i, i + 250}));
  assert(values(merge_all(lists)) == range(0, 500));
negative_numbers:
  vector<ListNode*> lists = {linked({-3, 0}), linked({-5, 2})};
  assert(values(merge_all(lists)) == vector<int>{-5, -3, 0, 2});
""")

M("largest-rectangle-in-histogram", """
int largest(vector<int>& heights) {
    int best = 0;
    // Where each bar starts that still goes on, and its height.
    vector<pair<int, int>> open;
    for (int i = 0; i <= heights.size(); i++) {
        int height = i < heights.size() ? heights[i] : 0, start = i;
        while (!open.empty() && open.back().second >= height) {
            start = open.back().first;
            best = max(best, open.back().second * (i - start));
            open.pop_back();
        }
        open.push_back({start, height});
    }
    return best;
}
""", lambda r: (ints(r, 0, 12, 2, 11),), slow="""
int largest(vector<int>& heights) {
    int best = 0;
    for (int i = 0; i < heights.size(); i++) {
        int low = heights[i];
        for (int j = i; j < heights.size(); j++) {
            low = min(low, heights[j]);
            best = max(best, low * (j - i + 1));
        }
    }
    return best;
}
""", tests="""
falling: largest([5, 4, 3, 2, 1]) == 9
all_equal: largest([3, 3, 3, 3]) == 12
a_hill: largest([1, 3, 5, 3, 1]) == 9
a_dip_in_the_middle: largest([6, 6, 2, 6, 6]) == 12
wide_across_a_dip: largest([4, 4, 3, 4, 4]) == 15
only_flat_ground: largest([0, 0, 1]) == 1
""", cpp_tests="""
long_row:
  vector<int> heights = joined(range(1, 1'000), vector<int>(300'000, 1'000));
  assert(largest(heights) == 300'000'000);
""")

M("maximum-depth-of-binary-tree", """
int depth(TreeNode* root) {
    return root ? max(depth(root->left), depth(root->right)) + 1 : 0;
}
""", lambda r: (shape(r, ints(r, -9, 9, 2, 14)),), tests="""
full: depth(tree(1, 2, 3, 4, 5, 6, 7)) == 3
only_right: depth(tree(1, None, 2, None, 3, None, 4)) == 4
right_is_deeper: depth(tree(1, 2, 3, None, None, None, 4)) == 3
negative_numbers: depth(tree(-1, -2)) == 2
hundred_in_a_row:
  root = tree(100)
  for value in range(99):
      root = TreeNode(value, root)
  assert depth(root) == 100
""", cpp_tests="""
hundred_in_a_row:
  TreeNode* root = tree({100});
  for (int value = 0; value < 99; value++) root = new TreeNode(value, root);
  assert(depth(root) == 100);
""")

def make(r):
    numbers = different(r, -20, 40, 3, 10)
    if r.random() < 0.5: numbers.insert(r.randint(0, len(numbers)), r.choice(numbers))
    return numbers,
M("contains-duplicate", """
bool has_duplicate(vector<int>& numbers) {
    unordered_set<int> seen;
    for (int n : numbers)
        if (!seen.insert(n).second) return true;
    return false;
}
""", make, slow="""
bool has_duplicate(vector<int>& numbers) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size(); j++)
            if (numbers[i] == numbers[j]) return true;
    return false;
}
""", tests="""
two_equal: has_duplicate([4, 4]) == True
two_different: has_duplicate([4, 5]) == False
first_and_last: has_duplicate([9, 1, 2, 3, 9]) == True
opposite_signs: has_duplicate([-3, 3]) == False
zero_twice: has_duplicate([0, 5, 0]) == True
big_numbers: has_duplicate([1_000_000_000, -1_000_000_000, 999_999_999]) == False
""", cpp_tests="""
long_list:
  vector<int> numbers = range(0, 400'000);
  assert(has_duplicate(numbers) == false);
""")

M("unique-paths", """
long long paths(int rows, int columns) {
    vector<long long> row(columns, 1);
    for (int r = 1; r < rows; r++)
        for (int c = 1; c < columns; c++) row[c] += row[c - 1];
    return row.back();
}
""", lambda r: (r.randint(1, 9), r.randint(1, 9)), note="The number always fits in a long long.", slow="""
long long paths(int rows, int columns) {
    return rows == 1 || columns == 1 ? 1 : paths(rows - 1, columns) + paths(rows, columns - 1);
}
""", tests="""
one_column: paths(12, 1) == 1
two_by_two: paths(2, 2) == 2
two_columns: paths(10, 2) == 10
ten_by_ten: paths(10, 10) == 48_620
same_both_ways:
  assert paths(4, 6) == 56
  assert paths(6, 4) == 56
""", cpp_tests="""
very_big:
  // Python's test has a grid with more ways than fit in a long long.
  assert(paths(30, 30) == 30'067'266'499'541'040LL);
""")

def make(r):
    # The two orders of a random tree.
    preorder, inorder = [], []
    def build(values):
        if not values: return
        i = r.randrange(len(values))
        preorder.append(values[i])
        build(values[:i]); inorder.append(values[i]); build(values[i + 1:])
    build(different(r, -20, 40, 2, 9))
    return preorder, inorder
M("construct-binary-tree-from-preorder-and-inorder-traversal", """
TreeNode* build(vector<int>& preorder, unordered_map<int, int>& places, int& next, int from, int to) {
    if (from == to) return nullptr;
    TreeNode* node = new TreeNode(preorder[next++]);
    int place = places[node->val];
    node->left = build(preorder, places, next, from, place);
    node->right = build(preorder, places, next, place + 1, to);
    return node;
}

TreeNode* build(vector<int>& preorder, vector<int>& inorder) {
    unordered_map<int, int> places;
    for (int i = 0; i < inorder.size(); i++) places[inorder[i]] = i;
    int next = 0;
    return build(preorder, places, next, 0, inorder.size());
}
""", make, starter="""
TreeNode* build(vector<int>& preorder, vector<int>& inorder) {
    
}
""", tests="""
three_nodes: level_order(build([1, 2, 3], [2, 1, 3])) == [1, 2, 3]
one_on_the_left: level_order(build([1, 2], [2, 1])) == [1, 2]
one_on_the_right: level_order(build([1, 2], [1, 2])) == [1, None, 2]
zigzag: level_order(build([1, 2, 3, 4], [2, 4, 3, 1])) == [1, 2, None, None, 3, 4]
gap_on_the_left: level_order(build([5, 3, 4, 8], [3, 4, 5, 8])) == [5, 3, 8, None, 4]
""")

M("container-with-most-water", """
int most_water(vector<int>& heights) {
    int low = 0, high = heights.size() - 1, best = 0;
    while (low < high) {
        best = max(best, (high - low) * min(heights[low], heights[high]));
        if (heights[low] < heights[high]) low++;
        else high--;
    }
    return best;
}
""", lambda r: (ints(r, 0, 20, 2, 10),), slow="""
int most_water(vector<int>& heights) {
    int best = 0;
    for (int i = 0; i < heights.size(); i++)
        for (int j = i + 1; j < heights.size(); j++) best = max(best, (j - i) * min(heights[i], heights[j]));
    return best;
}
""", tests="""
two_different_walls: most_water([2, 9]) == 2
one_has_no_height: most_water([0, 5]) == 0
rising: most_water([1, 2, 3, 4, 5]) == 6
falling: most_water([5, 4, 3, 2, 1]) == 6
high_ones_next_to_each_other: most_water([1, 2, 50, 50, 2, 1]) == 50
walls_in_between_dont_matter: most_water([3, 9, 9, 3]) == 9
""", cpp_tests="""
long_row:
  vector<int> heights(300'000, 1);
  assert(most_water(heights) == 299'999);
""")

M("letter-combinations-of-a-phone-number", """
vector<string> combinations(string digits) {
    const string keys[] = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    vector<string> answer;
    if (!digits.empty()) answer.push_back("");
    for (char digit : digits) {
        vector<string> longer;
        for (string& text : answer)
            for (char letter : keys[digit - '2']) longer.push_back(text + letter);
        answer = longer;
    }
    return answer;
}
""", lambda r: (word(r, "23456789", 2, 3),), ask="sorted({})", tests="""
same_digit_twice: sorted(combinations("22")) == ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]
order_of_the_digits_matters: sorted(combinations("32")) == ["da", "db", "dc", "ea", "eb", "ec", "fa", "fb", "fc"]
seven_has_four_letters: sorted(combinations("7")) == ["p", "q", "r", "s"]
eight_has_three_letters: sorted(combinations("8")) == ["t", "u", "v"]
""", cpp_tests="""
longer:
  auto found = sorted(combinations("7979"));
  assert(found.size() == 256);
  assert(unique(found.begin(), found.end()) == found.end());
every_key:
  vector<string> letters = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv"};
  for (int i = 0; i < 7; i++) {
      string all;
      for (string& letter : sorted(combinations(to_string(i + 2)))) all += letter;
      assert(all == letters[i]);
  }
""")

def make(r):
    board = ["".join(row) for row in table(r, "ABC"[:r.randint(2, 3)], 4, 4)]
    height, width = len(board), len(board[0])
    if height * width < 4: return None
    # Mostly a real walk, sometimes with a letter changed.
    at, seen, letters = (r.randrange(height), r.randrange(width)), set(), []
    for _ in range(r.randint(3, 8)):
        seen.add(at)
        letters.append(board[at[0]][at[1]])
        near = [(at[0] + a, at[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        near = [(a, b) for a, b in near if 0 <= a < height and 0 <= b < width and (a, b) not in seen]
        if not near: break
        at = r.choice(near)
    if len(letters) < 3: return None
    if r.random() < 0.6: letters.insert(r.randint(0, len(letters)), r.choice("ABC"))
    return board, "".join(letters)
M("word-search", """
bool walk(vector<vector<char>>& board, const string& word, int row, int column, int i) {
    if (i == word.size()) return true;
    if (row < 0 || column < 0 || row >= board.size() || column >= board[0].size() || board[row][column] != word[i]) return false;
    board[row][column] = 0;
    bool found = walk(board, word, row + 1, column, i + 1) || walk(board, word, row - 1, column, i + 1) ||
                 walk(board, word, row, column + 1, i + 1) || walk(board, word, row, column - 1, i + 1);
    board[row][column] = word[i];
    return found;
}

bool exists(vector<vector<char>>& board, string word) {
    for (int row = 0; row < board.size(); row++)
        for (int column = 0; column < board[0].size(); column++)
            if (walk(board, word, row, column, 0)) return true;
    return false;
}
""", make, tests="""
one_other_letter: exists(["A"], "B") == False
word_is_longer_than_the_board: exists(["AA"], "AAA") == False
upwards: exists(["C", "B", "A"], "ABC") == True
to_the_left: exists(["CBA"], "ABC") == True
starts_in_the_last_corner: exists(["XX", "XY"], "YX") == True
there_and_back: exists(["AB"], "ABA") == False
in_a_spiral: exists(["ABC", "HID", "GFE"], "ABCDEFGHI") == True
""")

M("find-all-anagrams-in-a-string", """
vector<int> find_anagrams(string text, string word) {
    // How many of each letter are still needed, and for how many letters that isn't 0.
    int need[256] = {}, wrong = 0;
    auto change = [&](unsigned char c, int by) {
        wrong -= need[c] != 0;
        need[c] += by;
        wrong += need[c] != 0;
    };
    for (char c : word) change(c, 1);
    vector<int> answer;
    int size = word.size();
    for (int i = 0; i < text.size(); i++) {
        change(text[i], -1);
        if (i >= size) change(text[i - size], 1);
        if (i >= size - 1 && !wrong) answer.push_back(i - size + 1);
    }
    return answer;
}
""", lambda r: (word(r, "abc"[:r.randint(2, 3)], 4, 14), word(r, "abc", 1, 3)), slow="""
vector<int> find_anagrams(string text, string word) {
    vector<int> answer;
    sort(word.begin(), word.end());
    for (int i = 0; i + word.size() <= text.size(); i++) {
        string piece = text.substr(i, word.size());
        sort(piece.begin(), piece.end());
        if (piece == word) answer.push_back(i);
    }
    return answer;
}
""", tests="""
one_letter: find_anagrams("abca", "a") == [0, 3]
all_equal: find_anagrams("aaaa", "aa") == [0, 1, 2]
only_at_the_end: find_anagrams("xxxabc", "cab") == [3]
one_letter_too_many: find_anagrams("aabc", "abcc") == []
broken_by_another_letter: find_anagrams("abxba", "ab") == [0, 3]
""", cpp_tests="""
long_text:
  string text = repeated(string("ab"), 200'000), word = repeated(string("ab"), 100'000);
  assert(find_anagrams(text, word) == range(0, 200'001));
""")

def make(r):
    count = r.randint(3, 10)
    names, links = r.sample(range(count), count), []
    for i in range(1, count):
        # Mostly long branches, so that the middle isn't obvious.
        other = i - 1 if r.random() < 0.5 else r.randrange(i)
        links.append(r.sample([names[i], names[other]], 2))
    r.shuffle(links)
    return count, links
M("minimum-height-trees", """
vector<int> best_roots(int count, vector<vector<int>>& links) {
    if (count == 1) return {0};
    vector<vector<int>> near(count);
    for (auto& link : links) {
        near[link[0]].push_back(link[1]);
        near[link[1]].push_back(link[0]);
    }
    vector<int> open(count), leaves;
    for (int i = 0; i < count; i++) {
        open[i] = near[i].size();
        if (open[i] == 1) leaves.push_back(i);
    }
    // Take away all the leaves, again and again, until only the middle is left.
    for (int left = count; left > 2;) {
        left -= leaves.size();
        vector<int> next;
        for (int leaf : leaves)
            for (int other : near[leaf])
                if (--open[other] == 1) next.push_back(other);
        leaves = next;
    }
    return leaves;
}
""", make, ask="sorted({})", slow="""
vector<int> best_roots(int count, vector<vector<int>>& links) {
    vector<vector<int>> near(count);
    for (auto& link : links) {
        near[link[0]].push_back(link[1]);
        near[link[1]].push_back(link[0]);
    }
    vector<int> best;
    int lowest = INT_MAX;
    for (int root = 0; root < count; root++) {
        vector<int> depth(count, -1), waiting = {root};
        depth[root] = 0;
        for (int i = 0; i < waiting.size(); i++)
            for (int other : near[waiting[i]])
                if (depth[other] < 0) {
                    depth[other] = depth[waiting[i]] + 1;
                    waiting.push_back(other);
                }
        int height = depth[waiting.back()];
        if (height < lowest) best.clear();
        lowest = min(lowest, height);
        if (height == lowest) best.push_back(root);
    }
    return best;
}
""", tests="""
three_in_a_row: sorted(best_roots(3, [[2, 0], [0, 1]])) == [0]
four_in_a_row: sorted(best_roots(4, [[0, 1], [1, 2], [2, 3]])) == [1, 2]
most_links_isnt_best: sorted(best_roots(8, [[0, 1], [0, 2], [0, 3], [0, 4], [4, 5], [5, 6], [6, 7]])) == [4, 5]
a_big_star: sorted(best_roots(7, [[6, i] for i in range(6)])) == [6]
two_stars: sorted(best_roots(6, [[0, 1], [0, 2], [0, 3], [3, 4], [3, 5]])) == [0, 3]
""", cpp_tests="""
many_nodes:
  vector<vector<int>> links;
  for (int i = 1; i < 65'535; i++) links.push_back({i, (i - 1) / 2});
  assert(best_roots(65'535, links) == vector<int>{0});
""")

def make(r):
    tasks = [c for c in "ABCDEF"[:r.randint(1, 6)] for _ in range(r.randint(1, 4))]
    r.shuffle(tasks)
    return "".join(tasks), r.randint(0, 4)
M("task-scheduler", """
int shortest_time(string tasks, int wait) {
    int counts[256] = {}, most = 0, groups = 0;
    for (unsigned char task : tasks) most = max(most, ++counts[task]);
    for (int count : counts) groups += count == most;
    return max((int)tasks.size(), (most - 1) * (wait + 1) + groups);
}
""", make, tests="""
all_different: shortest_time("ABCD", 3) == 4
waiting_only_between: shortest_time("AA", 4) == 6
just_enough_others: shortest_time("AABC", 2) == 4
one_gap_too_many: shortest_time("AAB", 2) == 4
three_most_common: shortest_time("AABBCC", 3) == 7
many_kinds: shortest_time("AAABBCCDDEEFF", 1) == 13
long_wait: shortest_time("AB" * 3, 100) == 204
""")

def make(r):
    calls, keys = [("", r.randint(1, 3))], []
    for _ in range(r.randint(9, 14)):
        if not keys or r.random() < 0.5:
            keys.append(r.randint(1, 5))
            calls.append(("put", keys[-1], r.randint(1, 99)))
        else:
            calls.append(("get", r.choice(keys)))
    return calls if sum(call[0] == "get" for call in calls) > 3 else None
M("lru-cache", """
class LRUCache {
public:
    LRUCache(int capacity) : capacity(capacity) {}
    int get(int key) {
        auto found = items.find(key);
        if (found == items.end()) return -1;
        use(found->second);
        return found->second.value;
    }
    void put(int key, int value) {
        Item& item = items[key];
        item.key = key;
        item.value = value;
        use(item);
        if (items.size() > capacity) {
            Item* oldest = ends.after;
            remove(*oldest);
            items.erase(oldest->key);
        }
    }
private:
    // They're linked in a circle: after ends comes the oldest, and before it is the newest.
    struct Item {
        int key = 0, value = 0;
        Item *before = this, *after = this;
    } ends;
    int capacity;
    unordered_map<int, Item> items;

    void remove(Item& item) {
        item.before->after = item.after;
        item.after->before = item.before;
    }
    void use(Item& item) {
        remove(item);
        item.before = ends.before;
        item.after = &ends;
        item.before->after = ends.before = &item;
    }
};
""", make, name="cache", slow="""
class LRUCache {
public:
    LRUCache(int capacity) : capacity(capacity) {}
    int get(int key) {
        for (int i = 0; i < items.size(); i++)
            if (items[i].first == key) {
                auto item = items[i];
                items.erase(items.begin() + i);
                items.push_back(item);
                return item.second;
            }
        return -1;
    }
    void put(int key, int value) {
        for (int i = 0; i < items.size(); i++)
            if (items[i].first == key) {
                items.erase(items.begin() + i);
                break;
            }
        items.push_back({key, value});
        if (items.size() > capacity) items.erase(items.begin());
    }
private:
    int capacity;
    vector<pair<int, int>> items;
};
""", starter="""
class LRUCache {
public:
    LRUCache(int capacity) {
        
    }

    int get(int key) {
        
    }

    void put(int key, int value) {
        
    }
};
""", tests="""
getting_keeps_it:
  cache = LRUCache(2)
  cache.put(1, 10)
  cache.put(2, 20)
  assert cache.get(1) == 10
  assert cache.get(1) == 10
  cache.put(3, 30)
  assert cache.get(1) == 10
  assert cache.get(2) == -1
a_failed_get_changes_nothing:
  cache = LRUCache(2)
  cache.put(1, 10)
  cache.put(2, 20)
  assert cache.get(9) == -1
  cache.put(3, 30)
  assert cache.get(1) == -1
  assert cache.get(2) == 20
  assert cache.get(3) == 30
removed_and_put_again:
  cache = LRUCache(1)
  cache.put(1, 10)
  cache.put(2, 20)
  cache.put(1, 11)
  assert cache.get(2) == -1
  assert cache.get(1) == 11
key_and_value_zero:
  cache = LRUCache(2)
  cache.put(0, 0)
  assert cache.get(0) == 0
  assert cache.get(1) == -1
""", cpp_tests="""
quick:
  LRUCache cache(200'000);
  for (int i = 0; i < 200'000; i++) cache.put(i, i);
  for (int i = 0; i < 200'000; i++) assert(cache.get(199'999 - i) == 199'999 - i);
quick_when_full:
  LRUCache cache(200'000);
  for (int i = 0; i < 400'000; i++) cache.put(i, i);
  assert(cache.get(199'999) == -1);
  assert(cache.get(200'000) == 200'000);
""", wrong=["""
class LRUCache {
public:
    LRUCache(int size) { capacity = size; }
    int get(int key) {
        auto found = items.find(key);
        if (found == items.end()) return -1;
        use(found->second);
        return found->second.value;
    }
    void put(int key, int value) {
        Item& item = items[key];
        item.key = key;
        item.value = value;
        use(item);
        if (items.size() > capacity) {
            Item* oldest = ends.after;
            remove(*oldest);
            items.erase(oldest->key);
        }
    }
private:
    // They're linked in a circle: after ends comes the oldest, and before it is the newest.
    struct Item {
        int key = 0, value = 0;
        Item *before = this, *after = this;
    } ends;
    inline static int capacity;
    unordered_map<int, Item> items;

    void remove(Item& item) {
        item.before->after = item.after;
        item.after->before = item.before;
    }
    void use(Item& item) {
        remove(item);
        item.before = ends.before;
        item.after = &ends;
        item.before->after = ends.before = &item;
    }
};
"""])

def make(r):
    values = different(r, -20, 40, 2, 11)
    return search_tree(r, values), r.randint(1, len(values))
M("kth-smallest-element-in-a-bst", """
int kth_smallest(TreeNode* root, int k) {
    vector<TreeNode*> waiting;
    while (true) {
        for (; root; root = root->left) waiting.push_back(root);
        root = waiting.back();
        waiting.pop_back();
        if (--k == 0) return root->val;
        root = root->right;
    }
}
""", make, tests="""
only_left: kth_smallest(tree(3, 2, None, 1), 2) == 2
only_right: kth_smallest(tree(1, None, 2, None, 3), 2) == 2
smallest_isnt_a_leaf: kth_smallest(tree(9, 1, None, None, 5), 1) == 1
just_after_the_root: kth_smallest(tree(5, 2, 9, 1, 3, 7), 5) == 7
all_negative: kth_smallest(tree(-5, -8, -2), 3) == -2
""", wrong=["""
vector<int> found;

void collect(TreeNode* node) {
    if (!node) return;
    collect(node->left);
    found.push_back(node->val);
    collect(node->right);
}

int kth_smallest(TreeNode* root, int k) {
    collect(root);
    return found[k - 1];
}
"""])
