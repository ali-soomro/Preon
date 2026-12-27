"""Writes the tests in C++. They're defined once, in Python, and translated here.

Whatever can be worked out beforehand is: `list(range(3)) + [9]` becomes {0, 1, 2, 9}. Only calls to things that
exist in the C++ files stay calls. A test that can't be translated raises Untranslatable, and then needs a C++
version of its own in more_*.py.
"""
import ast, re

class Untranslatable(Exception):
    pass

INCLUDES = "\n".join(f"#include <{name}>" for name in "algorithm climits queue string unordered_map unordered_set vector".split()) + "\nusing namespace std;"

STRUCTS = {
"list": """
struct ListNode {
    int val;
    ListNode* next;
    ListNode(int val = 0, ListNode* next = nullptr) : val(val), next(next) {}
};
""",
"tree": """
struct TreeNode {
    int val;
    TreeNode *left, *right;
    TreeNode(int val = 0, TreeNode* left = nullptr, TreeNode* right = nullptr) : val(val), left(left), right(right) {}
};
"""}

# In the order they're written, because some use others.
HELPERS = {
"range": """
// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}
""",
"joined": """
template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}
""",
"repeated": """
// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}
""",
"sorted": """
template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}
""",
"groups": """
// Puts them in order, so that any order of yours is fine.
template <class T> T groups(T answer) {
    for (auto& group : answer) sort(group.begin(), group.end());
    sort(answer.begin(), answer.end());
    return answer;
}
""",
"linked": """
// linked({1, 2}) makes 1 -> 2.
ListNode* linked(const vector<int>& items) {
    ListNode* head = nullptr;
    for (int i = items.size() - 1; i >= 0; i--) head = new ListNode(items[i], head);
    return head;
}
""",
"values": """
// The values of a linked list.
vector<int> values(ListNode* node) {
    vector<int> found;
    for (; node; node = node->next) {
        found.push_back(node->val);
        assert(found.size() <= 100'000 && "the list goes round in a loop");
    }
    return found;
}
""",
"tree": """
// Builds a tree level by level, from left to right. null leaves a gap.
TreeNode* tree(const vector<optional<int>>& items) {
    vector<TreeNode*> nodes;
    for (auto item : items) nodes.push_back(item ? new TreeNode(*item) : nullptr);
    size_t child = 1;
    for (auto node : nodes) {
        if (node && child < nodes.size()) node->left = nodes[child++];
        if (node && child < nodes.size()) node->right = nodes[child++];
    }
    return nodes.empty() ? nullptr : nodes[0];
}
""",
"level_order": """
// The opposite of tree(...).
vector<optional<int>> level_order(TreeNode* root) {
    vector<optional<int>> found;
    vector<TreeNode*> waiting = {root};
    for (size_t i = 0; i < waiting.size(); i++) {
        TreeNode* node = waiting[i];
        found.push_back(node ? optional(node->val) : nullopt);
        if (node) waiting.insert(waiting.end(), {node->left, node->right});
        assert(waiting.size() < 1'000'000 && "the tree goes round in a loop");
    }
    while (!found.empty() && !found.back()) found.pop_back();
    return found;
}
""",
"find": """
// The node with this value.
TreeNode* find(TreeNode* root, int value) {
    if (!root || root->val == value) return root;
    TreeNode* left = find(root->left, value);
    return left ? left : find(root->right, value);
}
"""}

SIGNATURE = re.compile(r"^[ \t]*((?:const )?(?:long long|[A-Za-z_][\w:]*)(?:<[^()]*>)?(?: ?[*&])?)[ ]+([*&]?)(\w+)\(([^()]*(?:\([^()]*\)[^()]*)*)\)(?: const)?(?: : [^{]*)?[ ]*(?:\{|;)", re.M)

def split(text):
    """Splits at commas that aren't inside < >, ( ) or { }."""
    parts, depth, last = [], 0, ""
    for c in text:
        depth += (c in "<({") - (c in ">)}")
        if c == "," and depth == 0:
            parts.append(last.strip()); last = ""
        else:
            last += c
    return parts + [last.strip()] if last.strip() else parts

def parameter(text):
    """`vector<int>& numbers = {}` gives the type without its reference, the name, and whether it's changed."""
    text = text.split("=")[0].strip()
    found = re.match(r"(.*?)(\w+)$", text)
    kind = found[1].strip()
    changed = kind.endswith("&") and not kind.startswith("const ")
    return kind.removeprefix("const ").rstrip("& "), found[2], changed

def signatures(code):
    """The functions and methods in some C++, by name: what they return and take."""
    found = {}
    for kind, star, name, takes in SIGNATURE.findall(code):
        if kind.split()[0] in ("return", "else", "new", "throw", "struct", "class") or name in ("if", "for", "while", "switch"):
            continue
        found.setdefault(name, ((kind + star).removeprefix("const ").replace(" ", "").rstrip("&").replace("longlong", "long long"), [parameter(p) for p in split(takes)]))
    return found

def constructors(code):
    """What each class takes."""
    found = {}
    for name in re.findall(r"^(?:class|struct) (\w+)", code, re.M):
        made = re.search(rf"^\s+{name}\(([^()]*)\)", code, re.M)
        found[name] = [parameter(p) for p in split(made[1])] if made else []
    return found

def inside(kind):
    """vector<int> gives int."""
    return re.match(r"\w+<(.*)>$", kind)[1]

def text(value):
    out = ""
    for c in value:
        if c in '"\\': out += "\\" + c
        elif c == "\n": out += "\\n"
        elif c == "\t": out += "\\t"
        elif " " <= c <= "~": out += c
        else: raise Untranslatable(f"the character {c!r}")
    return f'"{out}"'

def literal(value, kind, outer=True):
    """A value that's known. Only the outermost braces need their type."""
    if kind.startswith("optional<"):
        return "null" if value is None else literal(value, inside(kind), outer)
    if kind.startswith("vector<"):
        if not isinstance(value, (list, tuple, str, range)): raise Untranslatable(f"{value!r} as {kind}")
        return (kind if outer else "") + "{" + ", ".join(literal(item, inside(kind), False) for item in value) + "}"
    if kind.startswith("pair<"):
        a, b = split(inside(kind))
        return (kind if outer else "") + "{" + literal(value[0], a, False) + ", " + literal(value[1], b, False) + "}"
    if kind == "string" and isinstance(value, str):
        return text(value)
    if kind == "char" and isinstance(value, str) and len(value) == 1:
        return "'" + (text(value)[1:-1] if value != '"' else '"').replace("'", "\\'") + "'"
    if kind == "bool" and isinstance(value, (bool, int)):
        return "true" if value else "false"
    if kind in ("int", "long long", "unsigned", "uint32_t") and isinstance(value, int) and not isinstance(value, bool):
        if kind == "int" and not -2 ** 31 <= value < 2 ** 31: raise Untranslatable(f"{value} doesn't fit in an int")
        if kind == "int": return "INT_MIN" if value == -2 ** 31 else str(value)
        if kind == "long long": return str(value) + "LL" if abs(value) >= 2 ** 31 else str(value)
        return str(value) + "u"
    if kind == "double" and isinstance(value, (int, float)):
        return repr(float(value))
    if kind.endswith("*") and value is None:
        return "nullptr"
    raise Untranslatable(f"{value!r} as {kind}")

def guess(value):
    if isinstance(value, bool): return "bool"
    if isinstance(value, int): return "int" if abs(value) < 2 ** 31 else "long long"
    if isinstance(value, float): return "double"
    if isinstance(value, str): return "string"
    if isinstance(value, (list, tuple)):
        kinds = {guess(item) for item in value if item is not None}
        if len(kinds) > 1: raise Untranslatable("a list of different things")
        kind = kinds.pop() if kinds else "int"
        return f"vector<{f'optional<{kind}>' if None in value else kind}>"
    raise Untranslatable(f"{value!r}")

SIGNS = {ast.Eq: "==", ast.NotEq: "!=", ast.Is: "==", ast.IsNot: "!=", ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">="}
SAME = {"plain", "sorted", "groups", "list"}
LONG = 700

class Writer:
    """Translates the body of one test."""

    def __init__(self, known, classes, python, varargs):
        self.known, self.classes, self.python, self.varargs = known, classes, python, varargs
        self.locals, self.lines, self.depth, self.used, self.constants = {}, [], 1, set(), {}

    def line(self, code):
        self.lines.append("    " * self.depth + code)

    def is_known(self, node):
        """Whether this can be worked out now, because nothing in it exists in C++ only."""
        for part in ast.walk(node):
            if isinstance(part, ast.Name) and (part.id in self.locals or part.id in self.known or part.id in self.classes):
                return False
            if isinstance(part, ast.Lambda): return False
        return True

    def value(self, node):
        return eval(compile(ast.Expression(node), "test", "eval"), self.python, dict(self.constants))

    def big(self, node, kind):
        """Something too long to write out."""
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "list" and len(node.args) == 1:
            node = node.args[0]
        if isinstance(node, ast.Name) and node.id in self.constants:
            raise Untranslatable("a long value")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "range":
            if kind != "vector<int>": raise Untranslatable(f"a range as {kind}")
            limits = [self.value(arg) for arg in node.args]
            if len(limits) == 1: limits = [0] + limits
            return f"range({', '.join(map(str, limits))})"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return f"joined({self.big(node.left, kind)}, {self.big(node.right, kind)})"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            return f"repeated({self.big(node.left, kind)}, {self.value(node.right)})"
        if isinstance(node, ast.ListComp) and len(node.generators) == 1 and not node.generators[0].ifs:
            loop = node.generators[0]
            names = {part.id for part in ast.walk(node.elt) if isinstance(part, ast.Name)}
            if isinstance(loop.target, ast.Name) and loop.target.id not in names and kind.startswith("vector<"):
                return f"{kind}({len(self.value(loop.iter))}, {self.big(node.elt, inside(kind))})"
        code = literal(self.value(node), kind)
        if len(code) > LONG: raise Untranslatable("too long to write out")
        return f"string({code})" if kind == "string" else code

    def constant(self, node, kind, outer=True):
        value = self.value(node)
        kind = kind or guess(value)
        if hasattr(value, "__len__") and len(value) > 150 or len(repr(value)) > LONG:
            return self.big(node, kind), kind
        return literal(value, kind, outer), kind

    def fresh(self, name):
        names = [name] + [f"{name}{i}" for i in range(2, 99)]
        return next(n for n in names if n not in self.locals and n not in self.known)

    def arguments(self, nodes, takes, python_name=None):
        if python_name in self.varargs and len(takes) == 1:
            return [self.packed(nodes, takes[0][0])]
        if len(nodes) > len(takes): raise Untranslatable("the number of arguments")
        out = []
        for node, (kind, name, changed) in zip(nodes, takes):
            if changed and not (isinstance(node, ast.Name) and node.id in self.locals):
                code, _ = self.expression(node, kind)
                name = self.fresh(name)
                # {1, 2} is enough when the type is already there.
                if code.startswith(kind + "{"): code = code[len(kind):]
                self.line(f"{kind} {name} = {code};")
                self.locals[name] = kind
                out.append(name)
            else:
                out.append(self.expression(node, kind, outer=False)[0])
        return out

    def packed(self, nodes, kind):
        """linked(1, 2) and linked(*range(9))"""
        if len(nodes) == 1 and isinstance(nodes[0], ast.Starred):
            return self.expression(nodes[0].value, kind, outer=False)[0]
        return self.expression(ast.fix_missing_locations(ast.List(elts=nodes, ctx=ast.Load())), kind, outer=False)[0]

    def expression(self, node, kind=None, outer=True):
        """The code, and its type if that's known."""
        if self.is_known(node):
            if isinstance(node, ast.Constant) and node.value is None and not (kind or "").startswith("optional"): return "nullptr", kind
            return self.constant(node, kind, outer)
        if isinstance(node, ast.Name):
            if node.id in self.locals: return node.id, self.locals[node.id]
            raise Untranslatable(f"the name {node.id}")
        if isinstance(node, ast.Starred): raise Untranslatable("a star")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id
            if name in self.known:
                back, takes = self.known[name]
                return f"{name}({', '.join(self.arguments(node.args, takes, name))})", back
            if name in self.classes:
                return f"{name}({', '.join(self.arguments(node.args, self.classes[name], name))})", name
            if name in SAME and len(node.args) == 1 and not node.keywords:
                code, kind = self.expression(node.args[0])
                return (code if name in ("plain", "list") else f"{name}({code})"), kind
            if name == "len" and len(node.args) == 1:
                return f"(int){self.expression(node.args[0])[0]}.size()", "int"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            thing, _ = self.expression(node.func.value)
            if node.func.attr not in self.known: raise Untranslatable(f"the method {node.func.attr}")
            back, takes = self.known[node.func.attr]
            return f"{thing}.{node.func.attr}({', '.join(self.arguments(node.args, takes))})", back
        if isinstance(node, ast.Attribute):
            thing, of = self.expression(node.value)
            return f"{thing}{'->' if (of or '').endswith('*') else '.'}{node.attr}", {"val": "int"}.get(node.attr, of)
        if isinstance(node, ast.BinOp) and type(node.op) in (ast.Add, ast.Sub, ast.Mult):
            (a, one), (b, two) = self.expression(node.left), self.expression(node.right)
            if one in ("int", "long long") and two in ("int", "long long"):
                # The same order as in Python.
                a, b = (f"({code})" if isinstance(part, ast.BinOp) else code for code, part in ((a, node.left), (b, node.right)))
                return f"{a} {({ast.Add: '+', ast.Sub: '-', ast.Mult: '*'})[type(node.op)]} {b}", one
        if isinstance(node, ast.Lambda) and len(node.args.args) == 1:
            name = node.args.args[0].arg
            self.locals[name] = "int"
            code = "true" if ast.unparse(node.body) == "True" else self.compared(node.body)
            del self.locals[name]
            return f"[](int {name}) {{ return {code}; }}", kind
        raise Untranslatable(ast.unparse(node)[:80])

    def compared(self, node):
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]) in SIGNS:
            one, kind = self.expression(node.left)
            return f"{one} {SIGNS[type(node.ops[0])]} {self.expression(node.comparators[0], kind)[0]}"
        raise Untranslatable(ast.unparse(node)[:80])

    def check(self, node):
        if isinstance(node, ast.Compare) and len(node.ops) == 1:
            left, op, right = node.left, node.ops[0], node.comparators[0]
            sign = SIGNS.get(type(op))
            if not sign: raise Untranslatable(ast.unparse(node)[:80])
            # Several at once are clearer one by one.
            calls = self.unrolled(left)
            if calls is not None and isinstance(op, ast.Eq) and self.is_known(right):
                expected = self.value(right)
                if len(expected) != len(calls): raise Untranslatable("lists of different lengths")
                for (call, constants), value in zip(calls, expected):
                    before = self.constants
                    self.constants = {**before, **constants}
                    self.check(ast.Compare(left=call, ops=[ast.Eq()], comparators=[ast.parse(repr(value), mode="eval").body]))
                    self.constants = before
                return
            one, kind = self.expression(left)
            two, _ = self.expression(right, kind)
            self.line(f"assert({one} {sign} {two});")
            return
        code, kind = self.expression(node)
        if kind != "bool": raise Untranslatable(ast.unparse(node)[:80])
        self.line(f"assert({code});")

    def unrolled(self, node):
        """[a.pop(), a.pop()] or [a.has(x) for x in ...], as separate calls with the values of their names."""
        if self.is_known(node): return None
        if isinstance(node, (ast.List, ast.Tuple)) and not any(isinstance(item, ast.Starred) for item in node.elts):
            return [(item, {}) for item in node.elts]
        if isinstance(node, ast.ListComp) and len(node.generators) == 1 and not node.generators[0].ifs and self.is_known(node.generators[0].iter):
            loop = node.generators[0]
            items = list(self.value(loop.iter))
            if len(items) > 40: raise Untranslatable("a long comprehension")
            if isinstance(loop.target, ast.Name): return [(node.elt, {loop.target.id: item}) for item in items]
            if isinstance(loop.target, ast.Tuple): return [(node.elt, dict(zip([t.id for t in loop.target.elts], item))) for item in items]
        return None

    def statement(self, node):
        if isinstance(node, ast.Assert): return self.check(node.test)
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            return self.line(self.expression(node.value)[0] + ";")
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if self.is_known(node.value) and not isinstance(node.value, ast.Constant):
                value = self.value(node.value)
                if isinstance(value, (list, str)):
                    code, kind = self.constant(node.value, None)
                    self.line(f"{kind} {name} = {code.removeprefix(kind)};")
                    self.locals[name] = kind
                    return
            if self.is_known(node.value):
                self.constants[name] = self.value(node.value)
                return
            code, kind = self.expression(node.value)
            if kind in self.classes and code.startswith(kind + "("):
                inner = code[len(kind) + 1:-1]
                self.line(f"{kind} {name}({inner});" if inner else f"{kind} {name};")
            else:
                self.line(f"auto {name} = {code};")
            self.locals[name] = kind
            return
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Attribute):
            return self.line(f"{self.expression(node.targets[0])[0]} = {self.expression(node.value)[0]};")
        if isinstance(node, ast.For) and not node.orelse and isinstance(node.target, ast.Name) and self.is_known(node.iter):
            name, items = node.target.id, node.iter
            if isinstance(items, ast.Call) and isinstance(items.func, ast.Name) and items.func.id == "range":
                limits = [self.value(arg) for arg in items.args]
                start, end, step = (0, limits[0], 1) if len(limits) == 1 else (*limits, 1) if len(limits) == 2 else limits
                move = {1: f"{name}++", -1: f"{name}--"}.get(step, f"{name} += {step}")
                self.line(f"for (int {name} = {start}; {name} {'<' if step > 0 else '>'} {end}; {move}) {{")
                self.locals[name] = "int"
            else:
                code, kind = self.constant(items, None)
                self.line(f"for ({inside(kind)} {name} : {code}) {{")
                self.locals[name] = inside(kind)
            self.depth += 1
            for part in node.body: self.statement(part)
            self.depth -= 1
            self.line("}")
            del self.locals[name]
            return
        raise Untranslatable(ast.unparse(node)[:80])

def translate(body, known, classes, python, varargs):
    """The lines of a test in C++."""
    writer = Writer(known, classes, python, varargs)
    for node in ast.parse("\n".join(body)).body:
        writer.statement(node)
    return writer.lines
