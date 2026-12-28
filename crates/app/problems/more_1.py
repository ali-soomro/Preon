# The C++ side and the random tests of source_1.py. See M in build.py for the format.
from build import M, ints, different, word, table, shape, search_tree

def make(r):
    numbers = different(r, -30, 30, 2, 9)
    a, b = r.sample(range(len(numbers)), 2)
    target = numbers[a] + numbers[b]
    pairs = sum(x + y == target for i, x in enumerate(numbers) for y in numbers[i + 1:])
    return (numbers, target) if pairs == 1 else None
M("two-sum", """
vector<int> two_sum(vector<int>& numbers, int target) {
    unordered_map<int, int> seen;
    for (int i = 0; i < numbers.size(); i++) {
        auto found = seen.find(target - numbers[i]);
        if (found != seen.end()) return {found->second, i};
        seen[numbers[i]] = i;
    }
    return {};
}
""", make, ask="sorted({})", slow="""
vector<int> two_sum(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        for (int j = i + 1; j < numbers.size(); j++)
            if (numbers[i] + numbers[j] == target) return {i, j};
    return {};
}
""", tests="""
two_numbers: sorted(two_sum([1, 2], 3)) == [0, 1]
at_both_ends: sorted(two_sum([10, 1, 2, 3, -10], 0)) == [0, 4]
half_of_the_target_is_there_once: sorted(two_sum([5, 1, 9], 10)) == [1, 2]
big_numbers: sorted(two_sum([1_000_000_000, 5, -1_000_000_000, 7], 0)) == [0, 2]
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(range(0, 400'000), {1'000'000, 2'000'000});
  assert(sorted(two_sum(numbers, 3'000'000)) == vector<int>{400'000, 400'001});
""", wrong=["""
unordered_map<int, int> seen;

vector<int> two_sum(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++) {
        if (seen.count(target - numbers[i])) return {seen[target - numbers[i]], i};
        seen[numbers[i]] = i;
    }
    return {};
}
"""])

def make(r):
    def balanced(depth):
        return "".join(r.choice(["{}", "()", "[]"]) if depth == 0 or r.random() < 0.4 else (lambda b: b[0] + balanced(depth - 1) + b[1])(r.choice(["{}", "()", "[]"])) for _ in range(r.randint(1, 2)))
    text = list(balanced(r.randint(1, 3)))
    if r.random() < 0.5: text[r.randrange(len(text))] = r.choice("()[]{}")
    return "".join(text),
M("valid-parentheses", """
bool is_valid(string text) {
    vector<char> open;
    for (char c : text) {
        if (c == '(' || c == '[' || c == '{') {
            open.push_back(c);
            continue;
        }
        char wanted = c == ')' ? '(' : c == ']' ? '[' : '{';
        if (open.empty() || open.back() != wanted) return false;
        open.pop_back();
    }
    return open.empty();
}
""", make, slow="""
bool is_valid(string text) {
    while (true) {
        int at = -1;
        for (int i = 0; i + 1 < text.size(); i++) {
            string pair = text.substr(i, 2);
            if (pair == "()" || pair == "[]" || pair == "{}") at = i;
        }
        if (at < 0) return text.empty();
        text.erase(at, 2);
    }
}
""", tests="""
one_left_open: is_valid("()[") == False
one_too_many: is_valid("())") == False
only_an_opening_one: is_valid("{") == False
right_counts_wrong_order: is_valid("[(])") == False
two_nested_groups: is_valid("{[]}([])") == True
""", cpp_tests="""
long_text:
  string text = repeated(string("("), 100'000) + repeated(string(")"), 100'000);
  assert(is_valid(text) == true);
""")

M("merge-two-sorted-lists", """
ListNode* merge(ListNode* first, ListNode* second) {
    ListNode start;
    ListNode* end = &start;
    while (first && second) {
        ListNode*& smaller = first->val <= second->val ? first : second;
        end = end->next = smaller;
        smaller = smaller->next;
    }
    end->next = first ? first : second;
    return start.next;
}
""", lambda r: (sorted(ints(r, -20, 20, 0, 6)), sorted(ints(r, -20, 20, 0, 6))), tests="""
all_equal: values(merge(linked(2, 2), linked(2, 2, 2))) == [2, 2, 2, 2, 2]
taking_turns: values(merge(linked(1, 3, 5), linked(2, 4, 6))) == [1, 2, 3, 4, 5, 6]
all_bigger: values(merge(linked(1, 2), linked(5, 6))) == [1, 2, 5, 6]
longer: values(merge(linked(*range(0, 400, 2)), linked(*range(1, 400, 2)))) == list(range(400))
""")

M("best-time-to-buy-and-sell-stock", """
int max_profit(vector<int>& prices) {
    int best = 0, lowest = INT_MAX;
    for (int price : prices) {
        lowest = min(lowest, price);
        best = max(best, price - lowest);
    }
    return best;
}
""", lambda r: (ints(r, 0, 60, 2, 10),), slow="""
int max_profit(vector<int>& prices) {
    int best = 0;
    for (int i = 0; i < prices.size(); i++)
        for (int j = i + 1; j < prices.size(); j++) best = max(best, prices[j] - prices[i]);
    return best;
}
""", tests="""
only_rising: max_profit([1, 2, 3, 4]) == 3
never_changes: max_profit([7, 7, 7]) == 0
two_days: max_profit([2, 9]) == 7
two_falling_days: max_profit([9, 2]) == 0
best_before_the_low: max_profit([2, 10, 1, 4]) == 8
""", cpp_tests="""
many_days:
  vector<int> prices = joined(range(400'000, 0, -1), {50'000});
  assert(max_profit(prices) == 49'999);
""")

def make(r):
    half = word(r, "aAbB1 ,", 1, 6)
    text = list(half + r.choice(["", "c"]) + half[::-1].swapcase())
    if r.random() < 0.5: text[r.randrange(len(text))] = r.choice("xy2")
    return "".join(text),
M("valid-palindrome", """
bool is_palindrome(string text) {
    int left = 0, right = text.size() - 1;
    while (left < right) {
        if (!isalnum(text[left])) left++;
        else if (!isalnum(text[right])) right--;
        else if (tolower(text[left++]) != tolower(text[right--])) return false;
    }
    return true;
}
""", make, tests="""
only_the_middle_differs: is_palindrome("abcxba") == False
one_symbol: is_palindrome("!") == True
two_letters: is_palindrome("ab") == False
symbols_on_one_side: is_palindrome("aba...") == True
digits: is_palindrome("12:21") == True
""")

M("invert-binary-tree", """
TreeNode* invert(TreeNode* root) {
    if (!root) return nullptr;
    TreeNode* left = invert(root->left);
    root->left = invert(root->right);
    root->right = left;
    return root;
}
""", lambda r: (shape(r, ints(r, -9, 9, 2, 9)),), tests="""
one_node: level_order(invert(tree(5))) == [5]
only_right: level_order(invert(tree(1, None, 2, None, 3))) == [1, 2, None, 3]
equal_values: level_order(invert(tree(1, 1, 1, 1))) == [1, 1, 1, None, None, None, 1]
""")

def make(r):
    first = word(r, "abc", 1, 7)
    second = r.sample(first, len(first))
    if r.random() < 0.5: second[r.randrange(len(second))] = r.choice("abcd")
    return first, "".join(second)
M("valid-anagram", """
bool is_anagram(string first, string second) {
    sort(first.begin(), first.end());
    sort(second.begin(), second.end());
    return first == second;
}
""", make, slow="""
bool is_anagram(string first, string second) {
    for (char c : first) {
        auto at = second.find(c);
        if (at == string::npos) return false;
        second.erase(at, 1);
    }
    return second.empty();
}
""", tests="""
reversed: is_anagram("abcde", "edcba") == True
one_letter_changed: is_anagram("aab", "abb") == False
second_is_shorter: is_anagram("aab", "ab") == False
""", cpp_tests="""
long_text:
  string first = repeated(string("ab"), 1'000'000);
  string second = string(1'000'000, 'b') + string(1'000'000, 'a');
  assert(is_anagram(first, second) == true);
""", wrong=["""
int cnt[256];

bool is_anagram(string first, string second) {
    if (first.size() != second.size()) return false;
    for (char c : first) cnt[c]++;
    for (char c : second) if (--cnt[c] < 0) return false;
    return true;
}
"""])

def make(r):
    numbers = sorted(different(r, -40, 40, 1, 10))
    return numbers, r.choice(numbers) if r.random() < 0.7 else r.randint(-45, 45)
M("binary-search", """
int search(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size() - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2;
        if (numbers[middle] == target) return middle;
        if (numbers[middle] < target) low = middle + 1;
        else high = middle - 1;
    }
    return -1;
}
""", make, slow="""
int search(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] == target) return i;
    return -1;
}
""", tests="""
too_small: search([1, 2, 3], 0) == -1
two_numbers: search([1, 3], 3) == 1
between_two: search([1, 3], 2) == -1
every_one:
  assert [search([2, 4, 6, 8, 10, 12], n) for n in [2, 4, 6, 8, 10, 12]] == [0, 1, 2, 3, 4, 5]
""", cpp_tests="""
few_looks:
  vector<int> numbers = range(0, 1'000'000);
  for (int i = 0; i < 100'000; i++) assert(search(numbers, i * 10) == i * 10);
""")

def make(r):
    image = table(r, [0, 1, 1, 1], 4, 4)
    return image, r.randrange(len(image)), r.randrange(len(image[0])), r.randint(0, 3)
M("flood-fill", """
vector<vector<int>> flood_fill(vector<vector<int>>& image, int row, int column, int color) {
    int old = image[row][column];
    if (old == color) return image;
    vector<pair<int, int>> waiting = {{row, column}};
    while (!waiting.empty()) {
        auto [r, c] = waiting.back();
        waiting.pop_back();
        if (r < 0 || c < 0 || r >= image.size() || c >= image[0].size() || image[r][c] != old) continue;
        image[r][c] = color;
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}}) waiting.push_back({a, b});
    }
    return image;
}
""", make, tests="""
everything: flood_fill([[1, 1], [1, 1]], 0, 1, 3) == [[3, 3], [3, 3]]
new_color_is_already_nearby: flood_fill([[1, 2, 1]], 0, 0, 2) == [[2, 2, 1]]
one_column: flood_fill([[1], [1], [0], [1]], 1, 0, 9) == [[9], [9], [0], [1]]
""")

M("maximum-subarray", """
int max_sum(vector<int>& numbers) {
    int best = numbers[0], here = 0;
    for (int n : numbers) {
        here = max(n, here + n);
        best = max(best, here);
    }
    return best;
}
""", lambda r: (ints(r, -12, 9, 2, 10),), slow="""
int max_sum(vector<int>& numbers) {
    int best = numbers[0];
    for (int i = 0; i < numbers.size(); i++) {
        int total = 0;
        for (int j = i; j < numbers.size(); j++) best = max(best, total += numbers[j]);
    }
    return best;
}
""", tests="""
one_negative_number: max_sum([-4]) == -4
only_zeros: max_sum([0, 0]) == 0
through_a_small_dip: max_sum([4, -1, 5]) == 8
at_the_start: max_sum([6, 2, -9, 3]) == 8
zero_beats_negative: max_sum([-2, 0, -1]) == 0
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(repeated(vector<int>{1, -2}, 200'000), {3, 4});
  assert(max_sum(numbers) == 7);
""")

def make(r):
    values = different(r, 0, 30, 3, 11)
    a, b = r.sample(values, 2)
    items = ", ".join(map(str, search_tree(r, values)))
    return f"common_value([{items}], {a}, {b})"
M("lowest-common-ancestor-of-a-binary-search-tree", """
TreeNode* common_ancestor(TreeNode* root, TreeNode* p, TreeNode* q) {
    while (true) {
        if (p->val < root->val && q->val < root->val) root = root->left;
        else if (p->val > root->val && q->val > root->val) root = root->right;
        else return root;
    }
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
""")

def make(r):
    points = sorted(different(r, 0, 40, 0, 10))
    intervals = [[a, b] for a, b in zip(points[::2], points[1::2])]
    start = r.randint(0, 38)
    return intervals, [start, start + r.randint(0, 12)]
M("insert-interval", """
vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& added) {
    vector<vector<int>> answer;
    int i = 0, start = added[0], end = added[1];
    while (i < intervals.size() && intervals[i][1] < start) answer.push_back(intervals[i++]);
    for (; i < intervals.size() && intervals[i][0] <= end; i++) {
        start = min(start, intervals[i][0]);
        end = max(end, intervals[i][1]);
    }
    answer.push_back({start, end});
    while (i < intervals.size()) answer.push_back(intervals[i++]);
    return answer;
}
""", make, tests="""
covers_everything: insert([[2, 3], [5, 6]], [1, 9]) == [[1, 9]]
exactly_the_same: insert([[1, 5]], [1, 5]) == [[1, 5]]
touches_only_the_one_before: insert([[1, 2], [5, 6]], [2, 3]) == [[1, 3], [5, 6]]
touches_only_the_one_after: insert([[1, 2], [5, 6]], [4, 5]) == [[1, 2], [4, 6]]
one_point: insert([[1, 2], [5, 6]], [3, 3]) == [[1, 2], [3, 3], [5, 6]]
""")

def make(r):
    grid = table(r, [0, 1, 1, 1, 1], 5, 5)
    return (grid,) if any(0 in row for row in grid) and any(1 in row for row in grid) else None
M("01-matrix", """
vector<vector<int>> distances(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size();
    vector<vector<int>> answer(rows, vector<int>(columns, -1));
    vector<pair<int, int>> waiting;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++)
            if (grid[r][c] == 0) {
                answer[r][c] = 0;
                waiting.push_back({r, c});
            }
    for (int i = 0; i < waiting.size(); i++) {
        auto [r, c] = waiting[i];
        for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}})
            if (a >= 0 && b >= 0 && a < rows && b < columns && answer[a][b] < 0) {
                answer[a][b] = answer[r][c] + 1;
                waiting.push_back({a, b});
            }
    }
    return answer;
}
""", make, slow="""
vector<vector<int>> distances(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size();
    vector<vector<int>> answer(rows, vector<int>(columns, INT_MAX));
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            vector<vector<bool>> seen(rows, vector<bool>(columns));
            vector<vector<int>> waiting = {{r, c, 0}};
            seen[r][c] = true;
            for (int i = 0; i < waiting.size(); i++) {
                int x = waiting[i][0], y = waiting[i][1], d = waiting[i][2];
                if (grid[x][y] == 0) { answer[r][c] = d; break; }
                for (auto [a, b] : {pair{x + 1, y}, {x - 1, y}, {x, y + 1}, {x, y - 1}})
                    if (a >= 0 && b >= 0 && a < rows && b < columns && !seen[a][b]) {
                        seen[a][b] = true;
                        waiting.push_back({a, b, d + 1});
                    }
            }
        }
    return answer;
}
""", tests="""
only_zeros: distances([[0, 0], [0, 0]]) == [[0, 0], [0, 0]]
one_column: distances([[1], [1], [0]]) == [[2], [1], [0]]
zero_in_the_middle: distances([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == [[2, 1, 2], [1, 0, 1], [2, 1, 2]]
""", cpp_tests="""
big_grid:
  int size = 300;
  vector<vector<int>> grid(size, vector<int>(size, 1));
  grid[0][0] = 0;
  assert(distances(grid)[size - 1][size - 1] == 2 * (size - 1));
""")

def make(r):
    points = [[r.randint(-9, 9), r.randint(-9, 9)] for _ in range(r.randint(2, 7))]
    far = sorted(x * x + y * y for x, y in points)
    k = r.randint(1, len(points))
    return (points, k) if k == len(points) or far[k - 1] < far[k] else None
M("k-closest-points-to-origin", """
vector<vector<int>> closest(vector<vector<int>>& points, int k) {
    auto far = [](const vector<int>& p) { return p[0] * p[0] + p[1] * p[1]; };
    sort(points.begin(), points.end(), [&](auto& a, auto& b) { return far(a) < far(b); });
    points.resize(k);
    return points;
}
""", make, ask="sorted({})", tests="""
the_origin_itself: sorted(closest([[1, 0], [0, 0], [0, 1]], 1)) == [[0, 0]]
same_point_twice: sorted(closest([[2, 2], [9, 9], [2, 2]], 2)) == [[2, 2], [2, 2]]
negative_is_just_as_far: sorted(closest([[-5, 0], [4, 0], [0, -3]], 2)) == [[0, -3], [4, 0]]
""")

M("balanced-binary-tree", """
int height(TreeNode* node) {
    if (!node) return 0;
    int left = height(node->left), right = height(node->right);
    if (left < 0 || right < 0 || abs(left - right) > 1) return -1;
    return max(left, right) + 1;
}

bool is_balanced(TreeNode* root) {
    return height(root) >= 0;
}
""", lambda r: (shape(r, ints(r, 0, 9, 1, 7)),), tests="""
two_nodes: is_balanced(tree(1, 2)) == True
three_in_a_row: is_balanced(tree(1, 2, None, 3)) == False
three_in_a_row_on_the_right: is_balanced(tree(1, None, 2, None, 3)) == False
full: is_balanced(tree(1, 2, 3, 4, 5, 6, 7)) == True
""")

def make(r):
    items = ints(r, -9, 9, 1, 8)
    return f"has_cycle(looped({items!r}, {r.randrange(len(items)) if r.random() < 0.5 else -1}))"
M("linked-list-cycle", """
bool has_cycle(ListNode* head) {
    ListNode *slow = head, *fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
""", make, python="""
def looped(items, back_to):
    # The last node leads back to the one at this position, or nowhere if it's -1.
    nodes = [ListNode(item) for item in items]
    for node, after in zip(nodes, nodes[1:]):
        node.next = after
    nodes[-1].next = nodes[back_to] if back_to >= 0 else None
    return nodes[0]
""", helpers="""
// The last node leads back to the one at this position, or nowhere if it's -1.
ListNode* looped(const vector<int>& items, int back_to) {
    ListNode *head = linked(items), *target = nullptr, *node = head;
    for (int i = 0; ; i++, node = node->next) {
        if (i == back_to) target = node;
        if (!node->next) break;
    }
    node->next = target;
    return head;
}
""", tests="""
two_nodes_in_a_loop: has_cycle(looped([1, 2], 0)) == True
only_the_last_one_loops: has_cycle(looped([1, 2, 3, 4], 3)) == True
long_loop: has_cycle(looped(list(range(20_000)), 10_000)) == True
""")

def make(r):
    calls, size = [], 0
    for _ in range(r.randint(8, 14)):
        move = r.choice(["push", "push", "pop", "peek", "empty"]) if size else r.choice(["push", "push", "push", "empty"])
        calls.append((move, r.randint(1, 99)) if move == "push" else (move,))
        size += (move == "push") - (move == "pop")
    return calls
M("implement-queue-using-stacks", """
class MyQueue {
public:
    void push(int x) { inbox.push_back(x); }
    int pop() {
        int first = peek();
        outbox.pop_back();
        return first;
    }
    int peek() {
        if (outbox.empty())
            for (; !inbox.empty(); inbox.pop_back()) outbox.push_back(inbox.back());
        return outbox.back();
    }
    bool empty() { return inbox.empty() && outbox.empty(); }
private:
    vector<int> inbox, outbox;
};
""", make, name="queue", starter="""
class MyQueue {
public:
    MyQueue() {
        
    }

    void push(int x) {
        
    }

    // Remove the first one and return it.
    int pop() {
        
    }

    // Return the first one, but leave it there.
    int peek() {
        
    }

    bool empty() {
        
    }
};
""")

def make(r):
    n = r.randint(2, 300)
    return f"first_bad({n}, lambda version: version >= {r.randint(1, n)})"
M("first-bad-version", """
int first_bad(int n, function<bool(int)> is_bad) {
    int low = 1, high = n;
    while (low < high) {
        int middle = low + (high - low) / 2;
        if (is_bad(middle)) high = middle;
        else low = middle + 1;
    }
    return low;
}
""", make, slow="""
int first_bad(int n, function<bool(int)> is_bad) {
    for (int version = 1; ; version++)
        if (is_bad(version)) return version;
}
""", tests="""
very_many: first_bad(2_147_483_647, lambda version: version >= 2_000_000_000) == 2_000_000_000
two_versions: first_bad(2, lambda version: version >= 2) == 2
""", cpp_tests="""
few_questions:
  int asked = 0;
  auto is_bad = [&](int version) {
      asked++;
      return version >= 1'702'766;
  };
  assert(first_bad(2'000'000, is_bad) == 1'702'766);
  assert(asked < 60);
every_place:
  for (int n = 1; n < 20; n++)
      for (int bad = 1; bad <= n; bad++)
          assert(first_bad(n, [=](int version) { return version >= bad; }) == bad);
""")

M("ransom-note", """
bool can_write(string note, string magazine) {
    int left[256] = {};
    for (char c : magazine) left[c]++;
    for (char c : note)
        if (left[c]-- == 0) return false;
    return true;
}
""", lambda r: (word(r, "abc", 1, 5), word(r, "abcd", 3, 9)), tests="""
one_letter: can_write("a", "a") == True
magazine_is_shorter: can_write("abcd", "abc") == False
last_letter_runs_out: can_write("abca", "abcb") == False
order_doesnt_matter: can_write("cab", "xbyazc") == True
""")

M("longest-substring-without-repeating-characters", """
int longest(string text) {
    vector<int> last(256, -1);
    int start = 0, best = 0;
    for (int i = 0; i < text.size(); i++) {
        unsigned char c = text[i];
        start = max(start, last[c] + 1);
        last[c] = i;
        best = max(best, i - start + 1);
    }
    return best;
}
""", lambda r: (word(r, "abcdef"[:r.randint(2, 6)], 3, 14),), slow="""
int longest(string text) {
    int best = 0;
    for (int i = 0; i < text.size(); i++)
        for (int j = i; j < text.size(); j++) {
            bool fine = true;
            for (int a = i; a <= j; a++)
                for (int b = a + 1; b <= j; b++) fine &= text[a] != text[b];
            if (fine) best = max(best, j - i + 1);
        }
    return best;
}
""", tests="""
one_character: longest("z") == 1
no_repeats: longest("abcdef") == 6
longest_at_the_end: longest("aabcd") == 4
capitals_differ: longest("aAbB") == 4
digits: longest("0120123") == 4
""", cpp_tests="""
long_text:
  string letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
  assert(longest(repeated(letters, 5'000)) == 62);
""")

M("3sum", """
vector<vector<int>> three_sum(vector<int>& numbers) {
    sort(numbers.begin(), numbers.end());
    vector<vector<int>> found;
    for (int i = 0; i < numbers.size(); i++) {
        if (i && numbers[i] == numbers[i - 1]) continue;
        int low = i + 1, high = numbers.size() - 1;
        while (low < high) {
            int total = numbers[i] + numbers[low] + numbers[high];
            if (total < 0) low++;
            else if (total > 0) high--;
            else {
                found.push_back({numbers[i], numbers[low++], numbers[high]});
                while (low < high && numbers[low] == numbers[low - 1]) low++;
            }
        }
    }
    return found;
}
""", lambda r: (ints(r, -6, 6, 4, 9),), ask="groups({})", slow="""
vector<vector<int>> three_sum(vector<int>& numbers) {
    vector<vector<int>> found;
    int n = numbers.size();
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            for (int k = j + 1; k < n; k++)
                if (numbers[i] + numbers[j] + numbers[k] == 0) {
                    vector<int> group = {numbers[i], numbers[j], numbers[k]};
                    sort(group.begin(), group.end());
                    if (find(found.begin(), found.end(), group) == found.end()) found.push_back(group);
                }
    return found;
}
""", tests="""
only_positive: groups(three_sum([1, 2, 3])) == []
only_negative: groups(three_sum([-1, -2, -3])) == []
exactly_three: groups(three_sum([3, -1, -2])) == [[-2, -1, 3]]
two_groups_share_a_number: groups(three_sum([-3, 1, 2, 0, 3])) == [[-3, 0, 3], [-3, 1, 2]]
""", cpp_tests="""
long_list:
  vector<int> numbers = joined(range(1, 6'000), {-3});
  assert(groups(three_sum(numbers)) == vector<vector<int>>{{-3, 1, 2}});
""")

M("binary-tree-level-order-traversal", """
vector<vector<int>> levels(TreeNode* root) {
    vector<vector<int>> answer;
    vector<TreeNode*> now;
    if (root) now.push_back(root);
    while (!now.empty()) {
        vector<TreeNode*> next;
        answer.push_back({});
        for (TreeNode* node : now) {
            answer.back().push_back(node->val);
            if (node->left) next.push_back(node->left);
            if (node->right) next.push_back(node->right);
        }
        now = next;
    }
    return answer;
}
""", lambda r: (shape(r, ints(r, -9, 9, 2, 10)),), tests="""
only_right: levels(tree(1, None, 2, None, 3)) == [[1], [2], [3]]
full: levels(tree(1, 2, 3, 4, 5, 6, 7)) == [[1], [2, 3], [4, 5, 6, 7]]
negative_numbers: levels(tree(-1, -2, -3)) == [[-1], [-2, -3]]
""")

def make(r):
    count = r.randint(3, 6)
    links = [set() for _ in range(count)]
    for i in range(1, count):
        other = r.randrange(i)
        links[i].add(other); links[other].add(i)
    for _ in range(r.randint(0, 3)):
        a, b = r.sample(range(count), 2)
        links[a].add(b); links[b].add(a)
    return [sorted(others) for others in links],
M("clone-graph", """
Node* clone(Node* node) {
    if (!node) return nullptr;
    unordered_map<Node*, Node*> copies = {{node, new Node(node->val)}};
    vector<Node*> waiting = {node};
    for (int i = 0; i < waiting.size(); i++) {
        Node* old = waiting[i];
        for (Node* other : old->neighbors) {
            if (!copies.count(other)) {
                copies[other] = new Node(other->val);
                waiting.push_back(other);
            }
            copies[old]->neighbors.push_back(copies[other]);
        }
    }
    return copies[node];
}
""", make, count=15, ask="check_copy({args})", before="""
struct Node {
    int val;
    vector<Node*> neighbors;
    Node(int val = 0) : val(val) {}
};
""", helpers="""
void check_copy(const vector<vector<int>>& links) {
    // links[0] lists the positions of the first node's neighbours, and so on.
    vector<Node*> nodes;
    for (int i = 0; i < links.size(); i++) nodes.push_back(new Node(i + 1));
    for (int i = 0; i < links.size(); i++)
        for (int other : links[i]) nodes[i]->neighbors.push_back(nodes[other]);
    Node* copy = clone(nodes[0]);
    assert(copy != nullptr && "clone didn't return anything");
    assert(copy->val == 1);
    unordered_map<int, Node*> seen = {{1, copy}};
    vector<Node*> waiting = {copy};
    for (int i = 0; i < waiting.size(); i++) {
        Node* node = waiting[i];
        assert(count(nodes.begin(), nodes.end(), node) == 0 && "a node is an original, not a copy");
        for (Node* other : node->neighbors) {
            assert(other != nullptr);
            assert((!seen.count(other->val) || seen[other->val] == other) && "a node was copied twice");
            if (!seen.count(other->val)) {
                seen[other->val] = other;
                waiting.push_back(other);
            }
        }
    }
    vector<vector<int>> found, original;
    for (int i = 0; i < links.size(); i++) {
        assert(seen.count(i + 1) && "a node is missing from the copy");
        found.push_back({});
        for (Node* other : seen[i + 1]->neighbors) found.back().push_back(other->val - 1);
        original.push_back({});
        for (Node* other : nodes[i]->neighbors) original.back().push_back(other->val - 1);
        sort(found.back().begin(), found.back().end());
    }
    assert(found == links);
    assert(original == links);
    waiting = {clone(nodes[0])};
    for (int i = 0; i < waiting.size(); i++) {
        Node* node = waiting[i];
        assert((!seen.count(node->val) || seen[node->val] != node) && "a second copy of the same graph has nodes of the first one");
        for (Node* other : node->neighbors)
            if (std::count(waiting.begin(), waiting.end(), other) == 0) waiting.push_back(other);
    }
}
""")

def make(r):
    def part(depth):
        if depth == 0 or r.random() < 0.3: return [str(r.randint(-20, 20))]
        return part(depth - 1) + part(depth - 1) + [r.choice("+-*/")]
    tokens = part(3)
    try:
        stack = []
        for t in tokens:
            if t in "+-*/":
                b, a = stack.pop(), stack.pop()
                stack.append(a + b if t == "+" else a - b if t == "-" else a * b if t == "*" else int(a / b))
            else: stack.append(int(t))
            if abs(stack[-1]) > 10 ** 6: return None
    except ZeroDivisionError: return None
    return (tokens,) if len(tokens) > 1 else None
M("evaluate-reverse-polish-notation", """
int evaluate(vector<string>& tokens) {
    vector<int> stack;
    for (string& token : tokens) {
        if (token.size() > 1 || isdigit(token[0])) {
            stack.push_back(stoi(token));
            continue;
        }
        int b = stack.back();
        stack.pop_back();
        int& a = stack.back();
        if (token == "+") a += b;
        else if (token == "-") a -= b;
        else if (token == "*") a *= b;
        else a /= b;
    }
    return stack[0];
}
""", make, tests="""
order_matters_when_dividing: evaluate(["2", "8", "/"]) == 0
two_operators_at_the_end: evaluate(["1", "2", "3", "+", "-"]) == -4
times_zero: evaluate(["7", "0", "*"]) == 0
negative_result: evaluate(["3", "-5", "*"]) == -15
""")

def make(r):
    count = r.randint(2, 6)
    needs = []
    for _ in range(r.randint(1, 7)):
        a, b = r.sample(range(count), 2)
        if [a, b] not in needs: needs.append([a, b])
    return count, needs
M("course-schedule", """
bool can_finish(int count, vector<vector<int>>& needs) {
    vector<int> waiting_for(count), ready;
    vector<vector<int>> opens(count);
    for (auto& need : needs) {
        waiting_for[need[0]]++;
        opens[need[1]].push_back(need[0]);
    }
    for (int i = 0; i < count; i++)
        if (!waiting_for[i]) ready.push_back(i);
    for (int i = 0; i < ready.size(); i++)
        for (int next : opens[ready[i]])
            if (--waiting_for[next] == 0) ready.push_back(next);
    return ready.size() == count;
}
""", make, tests="""
one_course: can_finish(1, []) == True
long_chain: can_finish(6, [[5, 4], [4, 3], [3, 2], [2, 1], [1, 0]]) == True
circle_at_the_end_of_a_chain: can_finish(5, [[1, 0], [2, 1], [3, 2], [4, 3], [2, 4]]) == False
""")

def make(r):
    calls, words = [], []
    for _ in range(r.randint(8, 13)):
        move = r.choice(["insert", "search", "starts_with"]) if words else "insert"
        text = word(r, "ab", 1, 4)
        if move != "insert" and r.random() < 0.6: text = r.choice(words)[:r.randint(1, 4)]
        if move == "insert": words.append(text)
        calls.append((move, text))
    return calls
M("implement-trie-prefix-tree", """
class Trie {
public:
    void insert(string word) {
        Node* node = &root;
        for (char c : word) node = &node->next[c];
        node->is_word = true;
    }
    bool search(string word) {
        Node* node = walk(word);
        return node && node->is_word;
    }
    bool starts_with(string prefix) { return walk(prefix); }
private:
    struct Node {
        unordered_map<char, Node> next;
        bool is_word = false;
    } root;
    Node* walk(const string& text) {
        Node* node = &root;
        for (char c : text) {
            auto found = node->next.find(c);
            if (found == node->next.end()) return nullptr;
            node = &found->second;
        }
        return node;
    }
};
""", make, name="trie", tests="""
same_word_twice:
  trie = Trie()
  trie.insert("to")
  trie.insert("to")
  assert trie.search("to") == True
  assert trie.search("t") == False
other_first_letter:
  trie = Trie()
  trie.insert("cat")
  assert trie.starts_with("a") == False
  assert trie.search("at") == False
""", starter="""
class Trie {
public:
    Trie() {
        
    }

    void insert(string word) {
        
    }

    bool search(string word) {
        
    }

    bool starts_with(string prefix) {
        
    }
};
""", wrong=["""
#include <set>
set<string> words;

class Trie {
public:
    Trie() { words.clear(); }
    void insert(string word) { words.insert(word); }
    bool search(string word) { return words.count(word); }
    bool starts_with(string prefix) {
        auto next = words.lower_bound(prefix);
        return next != words.end() && next->substr(0, prefix.size()) == prefix;
    }
};
"""])

M("coin-change", """
int coin_change(vector<int>& coins, int amount) {
    vector<int> best(amount + 1, amount + 1);
    best[0] = 0;
    for (int a = 1; a <= amount; a++)
        for (int coin : coins)
            if (coin <= a) best[a] = min(best[a], best[a - coin] + 1);
    return best[amount] > amount ? -1 : best[amount];
}
""", lambda r: (different(r, 2, 15, 1, 4), r.randint(1, 60)), slow="""
int coin_change(vector<int>& coins, int amount) {
    if (amount == 0) return 0;
    int best = -1;
    for (int coin : coins)
        if (coin <= amount) {
            int rest = coin_change(coins, amount - coin);
            if (rest >= 0 && (best < 0 || rest + 1 < best)) best = rest + 1;
        }
    return best;
}
""", tests="""
exactly_one_coin: coin_change([3, 7], 7) == 1
only_small_coins: coin_change([1], 25) == 25
one_coin_never_fits: coin_change([5, 100], 15) == 3
odd_amount_from_even_coins: coin_change([2, 4, 6], 9) == -1
""")

def make(r):
    numbers = ints(r, -6, 6, 2, 7)
    return (numbers,)
M("product-of-array-except-self", """
vector<long long> products(vector<int>& numbers) {
    vector<long long> answer(numbers.size(), 1);
    long long before = 1, after = 1;
    for (int i = 0; i < numbers.size(); i++) {
        answer[i] = before;
        before *= numbers[i];
    }
    for (int i = numbers.size() - 1; i >= 0; i--) {
        answer[i] *= after;
        after *= numbers[i];
    }
    return answer;
}
""", make, note="Every product fits in a long long.", slow="""
vector<long long> products(vector<int>& numbers) {
    vector<long long> answer;
    for (int i = 0; i < numbers.size(); i++) {
        long long total = 1;
        for (int j = 0; j < numbers.size(); j++)
            if (i != j) total *= numbers[j];
        answer.push_back(total);
    }
    return answer;
}
""", tests="""
zero_at_the_end: products([2, 3, 0]) == [0, 0, 6]
all_negative: products([-1, -2, -3]) == [6, 3, 2]
only_ones: products([1, 1, 1]) == [1, 1, 1]
""", cpp_tests="""
long_list:
  vector<int> numbers = repeated(vector<int>{1, -1}, 200'000);
  assert(products(numbers) == repeated(vector<long long>{1, -1}, 200'000));
very_big_numbers:
  vector<int> numbers = {1'000'000'007, 1'000'000'009, 3};
  assert(products(numbers) == vector<long long>{3'000'000'027, 3'000'000'021, 1'000'000'016'000'000'063});
""")

M("climbing-stairs", """
int ways(int steps) {
    int now = 1, next = 1;
    while (steps--) {
        int sum = now + next;
        now = next;
        next = sum;
    }
    return now;
}
""", lambda r: (r.randint(4, 44),), count=15, slow="""
int ways(int steps) {
    return steps < 2 ? 1 : ways(steps - 1) + ways(steps - 2);
}
""", tests="""
four_steps: ways(4) == 5
ten_steps: ways(10) == 89
""", cpp_tests="""
many_steps:
  // 45 would fit in an int too, but not the number after it.
  for (int i = 0; i < 20; i++) assert(ways(44) == 1'134'903'170);
""")

M("longest-palindrome", """
int longest(string letters) {
    int counts[256] = {}, odd = 0;
    for (char c : letters) counts[c]++;
    for (int count : counts) odd += count % 2;
    return letters.size() - max(0, odd - 1);
}
""", lambda r: (word(r, "abcABC"[:r.randint(2, 6)], 3, 14),), tests="""
all_different: longest("abcdef") == 1
three_of_a_kind: longest("ccc") == 3
pairs_and_one: longest("aabbc") == 5
three_odd_groups: longest("aaabbbccc") == 7
""", wrong=["""
int cnt[256];

int longest(string letters) {
    int odd = 0;
    for (char c : letters) odd += ++cnt[c] % 2 ? 1 : -1;
    return letters.size() - max(0, odd - 1);
}
"""])

def make(r):
    calls, size = [], 0
    for _ in range(r.randint(9, 15)):
        move = r.choice(["push", "push", "pop", "top", "get_min", "get_min"]) if size else "push"
        calls.append((move, r.randint(-9, 9)) if move == "push" else (move,))
        size += (move == "push") - (move == "pop")
    return calls
M("min-stack", """
class MinStack {
public:
    void push(int x) { items.push_back({x, items.empty() ? x : min(x, items.back().second)}); }
    void pop() { items.pop_back(); }
    int top() { return items.back().first; }
    int get_min() { return items.back().second; }
private:
    vector<pair<int, int>> items;
};
""", make, name="stack", slow="""
class MinStack {
public:
    void push(int x) { items.push_back(x); }
    void pop() { items.pop_back(); }
    int top() { return items.back(); }
    int get_min() { return *min_element(items.begin(), items.end()); }
private:
    vector<int> items;
};
""", starter="""
class MinStack {
public:
    MinStack() {
        
    }

    void push(int x) {
        
    }

    // Remove the last one. Nothing needs to be returned.
    void pop() {
        
    }

    int top() {
        
    }

    int get_min() {
        
    }
};
""", tests="""
biggest_and_smallest_numbers:
  stack = MinStack()
  stack.push(2_147_483_647)
  stack.push(-2_147_483_648)
  assert stack.get_min() == -2_147_483_648
  stack.pop()
  assert stack.get_min() == 2_147_483_647
""", cpp_tests="""
quick:
  MinStack stack;
  for (int x = 0; x < 200'000; x++) {
      stack.push(x);
      assert(stack.get_min() == 0);
  }
quick_when_removing:
  MinStack stack;
  for (int x = 200'000; x > 0; x--) stack.push(x);
  for (int x = 1; x < 200'000; x++) {
      assert(stack.get_min() == x);
      stack.pop();
  }
""", wrong=["""
class MinStack {
public:
    void push(int x) {
        smallest = items.empty() ? x : min(x, smallest);
        items.push_back({x, smallest});
    }
    void pop() {
        items.pop_back();
        if (!items.empty()) smallest = items.back().second;
    }
    int top() { return items.back().first; }
    int get_min() { return smallest; }
private:
    inline static int smallest;
    vector<pair<int, int>> items;
};
"""])

M("reverse-linked-list", """
ListNode* reverse(ListNode* head) {
    ListNode* before = nullptr;
    while (head) {
        ListNode* next = head->next;
        head->next = before;
        before = head;
        head = next;
    }
    return before;
}
""", lambda r: (ints(r, -20, 20, 2, 9),), tests="""
equal_values: values(reverse(linked(1, 1, 2))) == [2, 1, 1]
same_in_both_directions: values(reverse(linked(1, 2, 1))) == [1, 2, 1]
three_nodes: values(reverse(linked(0, 1, 2))) == [2, 1, 0]
""")

def make(r):
    values = different(r, -20, 20, 2, 9)
    items = search_tree(r, values)
    if r.random() < 0.5:
        i = r.choice([i for i, item in enumerate(items) if item is not None])
        items[i] += r.choice([-12, -5, 5, 12])
    return items,
M("validate-binary-search-tree", """
bool within(TreeNode* node, long long low, long long high) {
    if (!node) return true;
    return low < node->val && node->val < high && within(node->left, low, node->val) && within(node->right, node->val, high);
}

bool is_search_tree(TreeNode* root) {
    return within(root, LLONG_MIN, LLONG_MAX);
}
""", make, tests="""
smallest_possible_number: is_search_tree(tree(-2_147_483_648)) == True
biggest_possible_number_on_the_right: is_search_tree(tree(0, None, 2_147_483_647)) == True
too_small_for_the_root: is_search_tree(tree(5, 3, 8, None, None, 4)) == False
only_right: is_search_tree(tree(1, None, 2, None, 3)) == True
""")

M("number-of-islands", """
int count_islands(vector<vector<char>>& grid) {
    int rows = grid.size(), columns = grid[0].size(), count = 0;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            if (grid[r][c] == '0') continue;
            count++;
            vector<pair<int, int>> waiting = {{r, c}};
            while (!waiting.empty()) {
                auto [a, b] = waiting.back();
                waiting.pop_back();
                if (a < 0 || b < 0 || a >= rows || b >= columns || grid[a][b] == '0') continue;
                grid[a][b] = '0';
                for (auto [x, y] : {pair{a + 1, b}, {a - 1, b}, {a, b + 1}, {a, b - 1}}) waiting.push_back({x, y});
            }
        }
    return count;
}
""", lambda r: (["".join(row) for row in table(r, "0111", 5, 5)],), tests="""
one_cell_of_land: count_islands(["1"]) == 1
one_cell_of_water: count_islands(["0"]) == 0
one_row: count_islands(["10110"]) == 2
one_column: count_islands(["1", "0", "1"]) == 2
long_way_round: count_islands(["11111", "00001", "11101", "10001", "11111"]) == 1
""")

M("rotting-oranges", """
int minutes(vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size(), fresh = 0, time = 0;
    vector<pair<int, int>> now;
    for (int r = 0; r < rows; r++)
        for (int c = 0; c < columns; c++) {
            if (grid[r][c] == 1) fresh++;
            if (grid[r][c] == 2) now.push_back({r, c});
        }
    while (fresh && !now.empty()) {
        vector<pair<int, int>> next;
        for (auto [r, c] : now)
            for (auto [a, b] : {pair{r + 1, c}, {r - 1, c}, {r, c + 1}, {r, c - 1}})
                if (a >= 0 && b >= 0 && a < rows && b < columns && grid[a][b] == 1) {
                    grid[a][b] = 2;
                    fresh--;
                    next.push_back({a, b});
                }
        now = next;
        time++;
    }
    return fresh ? -1 : time;
}
""", lambda r: (table(r, [0, 1, 1, 1, 1, 2], 5, 5),), tests="""
all_rotten: minutes([[2, 2], [2, 2]]) == 0
from_the_middle: minutes([[1, 1, 1], [1, 2, 1], [1, 1, 1]]) == 2
around_a_wall: minutes([[2, 0, 1], [1, 0, 1], [1, 1, 1]]) == 6
corners_dont_touch: minutes([[2, 0], [0, 1]]) == -1
""")

def make(r):
    numbers = sorted(different(r, -20, 40, 2, 9))
    turn = r.randrange(len(numbers))
    return numbers[turn:] + numbers[:turn], r.choice(numbers) if r.random() < 0.75 else r.randint(-25, 45)
M("search-in-rotated-sorted-array", """
int search(vector<int>& numbers, int target) {
    int low = 0, high = numbers.size() - 1;
    while (low <= high) {
        int middle = low + (high - low) / 2, m = numbers[middle];
        if (m == target) return middle;
        if (numbers[low] <= m) {
            if (numbers[low] <= target && target < m) high = middle - 1;
            else low = middle + 1;
        } else {
            if (m < target && target <= numbers[high]) low = middle + 1;
            else high = middle - 1;
        }
    }
    return -1;
}
""", make, slow="""
int search(vector<int>& numbers, int target) {
    for (int i = 0; i < numbers.size(); i++)
        if (numbers[i] == target) return i;
    return -1;
}
""", tests="""
one_number_not_there: search([1], 0) == -1
the_smallest: search([5, 6, 1, 2, 3], 1) == 2
the_biggest: search([5, 6, 1, 2, 3], 6) == 1
between_the_ends: search([5, 6, 1, 2, 3], 4) == -1
""", cpp_tests="""
few_looks:
  vector<int> numbers = joined(range(500'000, 1'000'000), range(0, 500'000));
  for (int i = 0; i < 100'000; i++) assert(search(numbers, i) == 500'000 + i);
every_one:
  vector<int> numbers = {6, 7, 9, 1, 2, 3, 5};
  for (int i = 0; i < 7; i++) assert(search(numbers, numbers[i]) == i);
""")

def make(r):
    return different(r, 2, 9, 2, 4), r.randint(4, 14)
M("combination-sum", """
void choose(vector<int>& numbers, int from, int left, vector<int>& chosen, vector<vector<int>>& found) {
    if (left == 0) found.push_back(chosen);
    for (int i = from; i < numbers.size(); i++) {
        if (numbers[i] > left) continue;
        chosen.push_back(numbers[i]);
        choose(numbers, i, left - numbers[i], chosen, found);
        chosen.pop_back();
    }
}

vector<vector<int>> combinations(vector<int>& numbers, int target) {
    vector<vector<int>> found;
    vector<int> chosen;
    choose(numbers, 0, target, chosen, found);
    return found;
}
""", make, count=20, ask="groups({})", tests="""
exactly_one_number: groups(combinations([4, 9], 4)) == [[4]]
all_too_big: groups(combinations([5, 6], 4)) == []
two_kinds: groups(combinations([3, 4], 12)) == [[3, 3, 3, 3], [4, 4, 4]]
""")

M("permutations", """
vector<vector<int>> permutations(vector<int>& numbers) {
    vector<vector<int>> found;
    sort(numbers.begin(), numbers.end());
    do found.push_back(numbers);
    while (next_permutation(numbers.begin(), numbers.end()));
    return found;
}
""", lambda r: (different(r, -9, 9, 2, 3),), count=20, ask="sorted({})", tests="""
negative_numbers: sorted(permutations([-1, 1])) == [[-1, 1], [1, -1]]
five_numbers:
  found = list(permutations([5, 3, 8, 1, 9]))
  assert len(found) == 120
  assert len({tuple(order) for order in found}) == 120, "some orders are there twice"
""", cpp_tests="""
six_numbers:
  vector<int> numbers = {1, 2, 3, 4, 5, 6};
  auto found = sorted(permutations(numbers));
  assert(found.size() == 720);
  assert(unique(found.begin(), found.end()) == found.end());
five_numbers:
  vector<int> numbers = {5, 3, 8, 1, 9};
  auto found = sorted(permutations(numbers));
  assert(found.size() == 120);
  assert(unique(found.begin(), found.end()) == found.end());
""")
