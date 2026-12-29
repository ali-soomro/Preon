"""Turns source_*.py and more_*.py into the files the editor uses.

    python3 build.py

lists.json has the lists: Grind 75 from techinterviewhandbook.org/grind75, and LeetCode's Top Interview 150.
A problem that's in both has one file for each language. Writes problems.json, files.rs, python/ and cpp/ for the
editor, and solutions/, slow/, wrong/ and right/ for checking the tests. The editor never shows the solutions.

source_*.py has each problem's description, its Python answer and its first tests. A test is `name: expression`,
or `name:` followed by lines that start with two spaces. more_*.py has the C++ answer, further tests, and what
random tests are made of: see M below. Every test is written in both languages, by cpp.py.
"""
import itertools, json, os, random, re, shutil, sys, textwrap
import cpp

ALL = {}
MORE = {}

LIST = '''
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
'''
LIST_HELPERS = '''
def linked(*items):
    """linked(1, 2) makes 1 -> 2."""
    head = None
    for item in reversed(items):
        head = ListNode(item, head)
    return head


def values(node):
    """The values of a linked list, as an ordinary list."""
    found = []
    while node:
        found.append(node.val)
        assert len(found) <= 100_000, "the list goes round in a loop"
        node = node.next
    return found
'''
TREE = '''
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
'''
TREE_HELPERS = {
'tree': '''
def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None
''',
'level_order': '''
def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found
''',
'find': '''
def find(root, value):
    """The node with this value."""
    if root is None or root.val == value:
        return root
    return find(root.left, value) or find(root.right, value)
'''}

PLAIN = '''
def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer
'''

def P(slug, head, about, tests, solution, uses="", before="", helpers="", starter="", slow="", wrap=None, wrap_helper="", wrong=()):
    assert slug not in ALL, slug
    ALL[slug] = dict(slug=slug, head=head, about=about.strip("\n"), tests=tests.strip("\n"), solution=solution.strip("\n"), uses=uses,
                     before=before.strip("\n"), helpers=(helpers + wrap_helper).strip("\n"), starter=starter.strip("\n"), slow=slow.strip("\n"), wrap=wrap, wrong=[body.strip("\n") for body in wrong])

def M(slug, answer, make=None, count=None, ask=None, tests="", cpp_tests="", helpers="", before="", starter="", slow="", name="", python="", note="", wrong=(), right=()):
    """The rest of a problem.

    answer     The whole C++ answer, including the function's first line. For a class, the whole class.
    make       make(r) returns the arguments of one random test as a tuple, or None to try again. It can also be
               all of the code that asks, as text. For a class, it
               returns a list of calls: ("push", 1), ("pop",). The first can be ("", 5) for what it's created with.
               The expected results come from the Python answer.
    count      How many random tests.
    ask        How random tests look at the answer: "sorted({})", or "after({args})" if a helper makes the call.
    tests      More tests, written as in source_*.py.
    cpp_tests  Tests that need a C++ version of their own, by the same names. The lines are C++.
    helpers    The C++ versions of this problem's own Python helpers, with the same names.
    before     C++ that's given above the answer, such as a Node.
    starter    For a class: what you start with.
    slow       A correct C++ answer that the tests must reject for being slow.
    name       What random tests call an object of the class.
    python     Further Python helpers, for new tests.
    note       A sentence that only the C++ description needs.
    wrong      C++ answers that the tests must reject. Most wrong answers are in Python, so these are for mistakes that
               only show in C++.
    right      C++ answers that the tests must accept.
    """
    assert slug not in MORE, slug
    MORE[slug] = dict(answer=answer.strip("\n"), make=make, count=count, ask=ask, tests=tests.strip("\n"), cpp_tests=cpp_tests.strip("\n"),
                      helpers=helpers.strip("\n"), before=before.strip("\n"), starter=starter.strip("\n"), slow=slow.strip("\n"), name=name, python=python.strip("\n"), note=note, wrong=[body.strip("\n") for body in wrong], right=[body.strip("\n") for body in right])

# ---- What random tests are made of ----

def ints(r, low, high, least, most):
    return [r.randint(low, high) for _ in range(r.randint(least, most))]

def different(r, low, high, least, most):
    return r.sample(range(low, high + 1), min(high + 1 - low, r.randint(least, most)))

def word(r, letters, least, most):
    return "".join(r.choice(letters) for _ in range(r.randint(least, most)))

def table(r, choices, rows, columns):
    """rows and columns are the most there can be."""
    height, width = r.randint(1, rows), r.randint(1, columns)
    return [[r.choice(choices) for _ in range(width)] for _ in range(height)]

def shape(r, values):
    """A tree with these values, as the items of tree(...)."""
    if not values: return []
    # Hand out the values to random places.
    root = {"v": values[0]}
    places = [(root, "l"), (root, "r")]
    for value in values[1:]:
        node, side = places.pop(r.randrange(len(places)))
        node[side] = {"v": value}
        places += [(node[side], "l"), (node[side], "r")]
    return flat(root)

def flat(root):
    found, waiting = [], [root]
    for node in waiting:
        found.append(node["v"] if node else None)
        if node: waiting += [node.get("l"), node.get("r")]
    while found and found[-1] is None: found.pop()
    return found

def search_tree(r, values):
    """A search tree with these values, which must be different, as the items of tree(...)."""
    root = None
    for value in values:
        if not root: root = {"v": value}; continue
        node = root
        while True:
            side = "l" if value < node["v"] else "r"
            if side not in node: node[side] = {"v": value}; break
            node = node[side]
    return flat(root) if root else []

# ---- Tests ----

def lines(text):
    """[(name, code on the same line, lines below it)]"""
    found = []
    for line in text.splitlines():
        head = re.match(r"(\w+):(?: (.*))?$", line)
        if head: found.append((head[1], head[2], []))
        else:
            assert line.startswith("  ") or not line, line
            found[-1][2].append(line[2:])
    return found

def body(p, code):
    """The Python for a test that's on one line."""
    if p["wrap"]:
        code = code.replace(p["wrap"][0], p["wrap"][1], 1).replace(p["wrap"][2], p["wrap"][3], 1)
    asked, _, expected = code.partition(" == ")
    ready = asked.startswith(("values(", "level_order(", "groups(", "after(", "[")) or (asked.startswith("sorted(") and "[[" not in expected)
    if expected.startswith(("[", "list(")) and not ready:
        code = f"plain({asked}) == {expected}"
    return [code if code.startswith(("check", "round_trip")) else "assert " + code]

def written(p):
    """The tests that were written by hand: [(name, lines of Python)]"""
    tests = [(name, body(p, code) if code else below) for name, code, below in lines(p["tests"] + "\n" + MORE[p["slug"]]["tests"])]
    names = [name for name, _ in tests]
    assert len(set(names)) == len(names), (p["slug"], "two tests have the same name")
    return tests

def title(p):
    """The name of the function or class, if there's one."""
    return p["head"].removeprefix("class ").split("(")[0]

def module(p, answer):
    """A Python answer with everything the tests need, as a namespace."""
    space = {"__name__": "answer"}
    exec(compile("\n\n".join([STRUCT[p["uses"]], p["before"], answer, helpers(p, p["tests"] + (MORE[p["slug"]]["ask"] or "")+ MORE[p["slug"]]["tests"] + "values( level_order( tree( plain("), PLAIN]), p["slug"], "exec"), space)
    return space

def passes(space, code):
    try:
        exec(compile("\n".join(code), "test", "exec"), dict(space))
        return True
    except Exception:
        return False

COUNT, CLASS_COUNT = 25, 12

def made(p):
    """Random tests: [(name, lines of Python)]. The same ones every time."""
    more = MORE[p["slug"]]
    if not more["make"]: return []
    r, space, empty = random.Random(p["slug"]), module(p, function(p, p["solution"])), module(p, start(p))
    is_class = p["head"].startswith("class ")
    count = more["count"] or (CLASS_COUNT if is_class else COUNT)
    ask = more["ask"] or {"list": "values({})", "tree": "level_order({})"}.get(answers_with(p), "{}")
    names, takes = takes_of(p)
    found, seen, answers = [], {tuple(code) for _, code in written(p)}, {}
    for attempt in range(6000):
        if len(found) == count: break
        made = more["make"](r)
        if made is None: continue
        if is_class:
            code = conversation(p, space, made, more["name"] or "thing")
        else:
            args = "" if isinstance(made, str) else ", ".join(argument(value, kind) for value, kind in zip(made, takes))
            asked = made if isinstance(made, str) else ask.replace("{args}", args).replace("{}", f"{title(p)}({args})")
            if asked.startswith(("check", "round_trip")): code = [asked]
            else:
                # The answer as it is, so that both languages compare the same thing.
                line = asked if not p["wrap"] else body(p, asked)[0].removeprefix("assert ")
                expected = eval(line, dict(space))
                if isinstance(expected, tuple): expected = list(expected)
                key = repr(expected)
                # Don't let one answer, such as False, take over.
                if attempt < 4000 and answers.get(key, 0) >= max(2, count * (0.52 if isinstance(expected, bool) else 0.2)): continue
                code = body(p, f"{asked} == {key}")
                if len(code[0]) > 400: continue
                answers[key] = answers.get(key, 0) + 1
        if tuple(code) in seen: continue
        assert passes(space, code), (p["slug"], code)
        # An empty answer must fail every test.
        if passes(empty, code): continue
        seen.add(tuple(code))
        found.append((f"random_{len(found) + 1}", code))
    assert len(found) >= min(count, 5), (p["slug"], "only", len(found), "random tests")
    return found

def sharing(own, empties):
    """A class whose objects all share what they hold. Each new one can empty it."""
    held = {}
    class Sharing(own):
        def __init__(self, *args):
            self.__dict__ = held
            if empties or not held: own.__init__(self, *args)
    return Sharing

def together(p, tests):
    """A test that makes several calls. In C++, each test has a process of its own, so no other one notices an answer
    that still remembers something from the call before."""
    space = module(p, function(p, p["solution"]))
    if p["head"].startswith("class "):
        name = MORE[p["slug"]]["name"]
        for one, other in itertools.permutations([code for test, code in tests if test.startswith("random_")], 2):
            other = [re.sub(rf"^(assert )?{name}\b", rf"\1other_{name}", line) for line in other]
            # Right after the other one, it's asked something, before a change could put things right again.
            middle = next((i for i in range(len(one) // 2, len(one)) if one[i].startswith("assert ")), len(one) // 2)
            code = one[:middle] + other + one[middle:]
            if not any(passes({**space, title(p): sharing(space[title(p)], empties)}, code) for empties in (True, False)):
                return [("two_of_them_share_nothing", code)]
    own = {name for name, _, _ in lines(MORE[p["slug"]]["cpp_tests"])}
    # Not the long ones, because all of them together have as much time as one test.
    long = re.compile(r"_000|\* \d{3}|range\((\d+, )?\d{3}|.{200}")
    quick = [f"test_{name}" for name, code in tests if not long.search(" ".join(code)) and name not in own]
    assert len(quick) >= 5, (p["slug"], "too few short tests")
    # Backwards too, because what's left of a call only shows if the right one comes after it.
    return [(AGAIN, [*named("tests = [", quick, "]"), "# " + REMEMBERS, "for test in tests + tests[::-1]:", "    test()"])]

AGAIN = "every_call_starts_fresh"
REMEMBERS = "All in one go. An answer that still remembers something from another call fails here."

def named(before, names, after):
    """A list of names in code, over several lines."""
    return textwrap.wrap(before + ", ".join(names) + after, 100, subsequent_indent=" " * len(before))

def argument(value, kind):
    if kind == "ListNode*": return f"linked({', '.join(map(repr, value))})" if value else "None"
    if kind == "TreeNode*": return f"tree({', '.join(map(repr, value))})" if value else "None"
    return repr(value)

def conversation(p, space, calls, name):
    """Turns a list of calls into a test, with the results that the answer gives."""
    first = calls[0][1:] if calls[0][0] == "" else ()
    calls = calls[1:] if calls[0][0] == "" else calls
    thing = space[title(p)](*first)
    code = [f"{name} = {title(p)}({', '.join(map(repr, first))})"]
    for method, *args in calls:
        result = getattr(thing, method)(*args)
        asked = f"{name}.{method}({', '.join(map(repr, args))})"
        code.append(asked if result is None else f"assert {asked} == {result!r}")
    return code

def signature(p):
    """The first line of the C++ function."""
    found = re.search(rf"^[^\s/#][^\n]*\b{title(p)}\([^\n]*\)(?= \{{)", MORE[p["slug"]]["answer"], re.M)
    assert found, (p["slug"], "the C++ answer has no", title(p))
    return found[0]

def given(p):
    """The C++ that you start from, without the answer."""
    more = MORE[p["slug"]]
    return more["starter"] or signature(p) + " {\n    \n}"

def takes_of(p):
    if not title(p) or p["head"].startswith("class "): return [], []
    takes = cpp.signatures(given(p))[title(p)][1]
    return [name for _, name, _ in takes], [kind for kind, _, _ in takes]

def answers_with(p):
    if not title(p) or p["head"].startswith("class "): return ""
    return {"ListNode*": "list", "TreeNode*": "tree"}.get(cpp.signatures(given(p))[title(p)][0], "")

STRUCT = {"": "", "list": LIST, "tree": TREE}

def helpers(p, used):
    """The Python helpers that some tests need."""
    parts = []
    used += p["helpers"]
    if p["uses"] == "list": parts.append(LIST_HELPERS)
    if p["uses"] == "tree": parts += [code for name, code in TREE_HELPERS.items() if name + "(" in used]
    if p["helpers"]: parts.append(p["helpers"])
    if "plain(" in used: parts.append(PLAIN)
    return "\n\n\n".join(part.strip("\n") for part in parts)

# ---- Files ----

def description(info, mark, stem, extension):
    comment = [info["title"], ""]
    for line in info["about"].splitlines():
        comment += textwrap.wrap(line, 84) + [""]
    comment += [info["url"], f"Press Cmd+B to run the tests, which are in tests/test_{stem}.{extension}."]
    return "\n".join((mark + " " + line).rstrip() for line in comment)

def start(p):
    return p["starter"] or f"def {p['head']}:\n    pass"

def python_file(p, info, answer):
    parts = [description(info, "#", info["stem"], "py"), STRUCT[p["uses"]].strip("\n"), p["before"], answer]
    return "\n\n\n".join(part for part in parts if part) + "\n"

def cpp_file(p, info, answer):
    words = {"True": "true", "False": "false", "None": "nullptr", "Taking a slice counts": "Copying a part counts",
             "two lists as stacks: append and pop at the end": "two vectors as stacks: push_back and pop_back"}
    info = dict(info, about=re.sub("|".join(rf"\b{word}\b" for word in words), lambda found: words[found[0]], info["about"]))
    more = MORE[p["slug"]]
    notes = [more["note"]] if more["note"] else []
    # In Python, no number is too big. From 100 million, products and even sums can be, in C++.
    without_text = re.sub(r'"[^"\n]*"', "", p["tests"] + more["tests"] + more["cpp_tests"])
    used = re.findall(r"\d+", re.sub(r"(?<=\d)[_'](?=\d)", "", without_text))
    if not notes and any(int(number) >= 10 ** 8 for number in used) and not re.search(r"32 bits|2147483648", info["about"]):
        notes.append("Some numbers are nearly as big as their type allows, so mind overflow along the way. The result always fits.")
    first, *rest = info["about"].split("\n")
    info["about"] = "\n".join([" ".join([first, *notes]), *rest])
    # Some compilers' other headers happen to include it, but not all.
    includes = cpp.INCLUDES.replace("#include <queue>", "#include <functional>\n#include <queue>") if "function<" in given(p) else cpp.INCLUDES
    parts = [description(info, "//", info["stem"], "cpp"), includes, cpp.STRUCTS.get(p["uses"], "").strip("\n"), MORE[p["slug"]]["before"], answer]
    return "\n\n".join(part for part in parts if part) + "\n"

ABOUT = "Tests for {stem}.{extension}. Press Cmd+B in either file to run them.", "You can add your own at the end. They're kept when these change."

def python_tests(p, info, tests):
    code = "\n\n\n".join(f"def test_{name}():\n" + "\n".join("    " + line if line else "" for line in below) for name, below in tests)
    code = "\n\n\n".join(part for part in (helpers(p, code), code) if part)
    names = re.findall(r"^(?:class|def) (\w+)", "\n".join([STRUCT[p["uses"]], p["before"], start(p)]), re.M)
    needed = [name for name in names if re.search(rf"\b{name}\b", code)]
    about = "\n".join("# " + line.format(stem=info["stem"], extension="py") for line in ABOUT)
    return f"{about}\n\nfrom {info['stem']} import {', '.join(needed)}\n\n\n{code}\n"

def cpp_tests(p, info, tests):
    more, answer = MORE[p["slug"]], module(p, function(p, p["solution"]))
    own = {name: ([code] if code else []) + below for name, code, below in lines(more["cpp_tests"])}
    for again in [below for name, below in tests if name == AGAIN]:
        own[AGAIN] = ["// " + REMEMBERS, *named("void (*preon_tests[])() = {", re.findall(r"\btest_\w+", "\n".join(again)), "};"),
                      "const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);", "for (int i = 0; i < count; i++) preon_tests[i]();", "for (int i = count; i--;) preon_tests[i]();"]
    generic = {"tree": ("TreeNode*", [("vector<optional<int>>", "items", False)]), "level_order": ("vector<optional<int>>", [("TreeNode*", "root", False)]),
               "find": ("TreeNode*", [("TreeNode*", "root", False), ("int", "value", False)]), "linked": ("ListNode*", [("vector<int>", "items", False)]),
               "values": ("vector<int>", [("ListNode*", "node", False)])}
    known = {name: generic[name] for name in {"tree": ("tree", "level_order", "find"), "list": ("linked", "values")}.get(p["uses"], ())}
    known |= cpp.signatures(more["helpers"]) | cpp.signatures(given(p))
    classes = cpp.constructors("\n".join([more["before"], given(p)]))
    varargs = {"linked", "tree"} | set(re.findall(r"def (\w+)\(\*", p["helpers"]))
    parts, problems = [], []
    for name, below in tests:
        try:
            code = ["    " + line if line else "" for line in own.pop(name)] if name in own else cpp.translate(below, known, classes, answer, varargs)
        except (cpp.Untranslatable, KeyError, SyntaxError) as problem:
            problems.append(f"{name}: {problem}")
            continue
        parts.append(f"void test_{name}() {{\n" + "\n".join(code) + "\n}")
    assert not own, (p["slug"], "no Python tests are called", list(own))
    if problems: raise SystemExit(f"{p['slug']}: these need a C++ version\n  " + "\n  ".join(problems))
    own_helpers, code = more["helpers"], "\n\n".join(parts)
    chosen = {}
    # Backwards, because helpers use earlier ones.
    for name, helper in reversed(cpp.HELPERS.items()):
        uses = {"linked": "list", "values": "list", "tree": "tree", "level_order": "tree", "find": "tree"}.get(name)
        if name in cpp.signatures(own_helpers) or (uses and uses != p["uses"]): continue
        if re.search(rf"(?<![\w.>]){name}\(", "\n".join([code, own_helpers, *chosen.values()])): chosen[name] = helper.strip("\n")
    # In a namespace that nobody would choose, so an answer can use any name.
    names = (set(chosen) | set(cpp.signatures(own_helpers))) - set(cpp.signatures(given(p)))
    calls = re.compile(rf"(?<![\w.>:])({'|'.join(sorted(names))})\(") if names else None
    def qualified(code):
        """The lines at the start are where helpers are defined, and the rest are calls."""
        return "\n".join(calls.sub(r"preon_test::\1(", line) if line.startswith(" ") else line for line in code.splitlines()) if calls else code
    space = [qualified(helper) for helper in [*reversed(chosen.values()), own_helpers] if helper]
    space = ["namespace preon_test {\n\n" + "\n\n".join(space) + "\n\n}  // namespace preon_test"] if space else []
    code = qualified(code)
    # Helpers can also be values, such as a board that several tests start from.
    for name in re.findall(r"^const [^(\n]*?(\w+) = ", own_helpers, re.M):
        code = re.sub(rf"(?<![\w.>:]){name}\b", f"preon_test::{name}", code)
    about = "\n".join("// " + line.format(stem=info["stem"], extension="cpp") for line in ABOUT)
    includes = f'#include "../{info["stem"]}.cpp"\n#include <cassert>'
    everything = "\n".join(space + [code])
    if "optional" in everything or "null" in re.findall(r"\w+", everything): includes += "\n#include <optional>"
    if "tmpfile(" in everything: includes += "\n#include <cstdio>"
    # A macro can't clash with what's in the answer.
    null = ["// A gap in a tree.\n#define null nullopt"] if "null" in re.findall(r"\w+", everything) else []
    return "\n\n".join([about, includes] + null + space + [code]) + "\n"

def function(p, body):
    if not p["head"] or p["head"].startswith("class "):
        return body
    return f"def {p['head']}:\n" + textwrap.indent(body, "    ")

def fingerprint(text):
    """The same as in problems.rs."""
    number = 0xcbf29ce484222325
    for byte in text.encode():
        number = (number ^ byte) * 0x100000001b3 % 2 ** 64
    return f"{number:016x}"

def sections(file, text):
    """What the editor may replace in a file that you've started: the description, or all of its tests."""
    if file.split("/")[0] == "tests": return [text.rstrip()]
    rows = text.split("\n")
    end = next(i for i, line in enumerate(rows) if not line.startswith(("#", "//")))
    found = ["\n".join(rows[:end])]
    # Tests used to be in the same file.
    return found + [text[text.index("# ---- Tests ----"):].rstrip()] if "# ---- Tests ----" in text else found

def remember(here, files):
    """Adds the fingerprints of sections that are about to change to earlier.json."""
    path = os.path.join(here, "earlier.json")
    earlier = json.load(open(path)) if os.path.exists(path) else {}
    for (folder, file), text in files.items():
        old = os.path.join(here, folder, file)
        if os.path.exists(old):
            now = sections(file, text)
            for before in sections(file, open(old).read()):
                known = earlier.setdefault(file, [])
                if before not in now and fingerprint(before) not in known:
                    known.append(fingerprint(before))
    earlier = {file: known for file, known in sorted(earlier.items()) if known}
    with open(path, "w") as out:
        json.dump(earlier, out, indent=1)
        out.write("\n")
    return earlier

def review(here):
    """Answers from the reviews of the tests: `### file W note` is wrong, and `### file B note` is right."""
    found = []
    with open(os.path.join(here, "reviewed.txt")) as text:
        for part in re.split(r"^### ", text.read(), flags=re.M)[1:]:
            head, body = part.split("\n", 1)
            name, kind = head.split(" ")[:2]
            found.append((name, kind != "W", body.strip("\n")))
    return found

def load(here, only=()):
    for prefix in ("source", "more"):
        for source in sorted(os.listdir(here)):
            if re.match(prefix + r"_\d+\.py$", source):
                with open(os.path.join(here, source)) as file:
                    text = file.read()
                if prefix == "more" and only and not any(f'M("{slug}"' in text for slug in only): continue
                __import__(source[:-3])
    for slug, more in MORE.items():
        p = ALL[slug]
        p["helpers"] = "\n\n\n".join(part for part in (p["helpers"], more["python"]) if part)

def stem(slug):
    name = re.sub(r"\W", "_", slug)
    return {"3sum": "three_sum", "01_matrix": "zero_one_matrix"}.get(name, name)

if __name__ == "__main__":
    sys.modules["build"] = sys.modules["__main__"]
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    # Only some of them, to try them out in another folder: build.py FOLDER slug slug
    out, only = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else (here, [])
    load(here, only)
    lists = json.load(open(os.path.join(here, "lists.json")))
    questions = {q["slug"]: q for questions in lists.values() for q in reversed(questions)}
    missing, extra = [slug for slug in questions if slug not in ALL or slug not in MORE], (set(ALL) | set(MORE)) - set(questions)
    assert only or out == here, "name the problems to try out in another folder"
    assert only or (not missing and not extra), (missing, extra)
    slugs = only or list(dict.fromkeys(q["slug"] for questions in lists.values() for q in questions))
    reviewed, files, checks, counts = review(here), {}, {}, []
    for slug in slugs:
        p = ALL[slug]
        info = dict(questions[slug], url=f"https://leetcode.com/problems/{slug}", stem=stem(slug), about=p["about"])
        py, cc, tests = info["stem"] + ".py", info["stem"] + ".cpp", written(p) + made(p)
        tests += together(p, tests)
        counts.append(len(tests))
        files["python", py] = python_file(p, info, start(p))
        files["python", "tests/test_" + py] = python_tests(p, info, tests)
        files["cpp", cc] = cpp_file(p, info, given(p))
        files["cpp", "tests/test_" + cc] = cpp_tests(p, info, tests)
        checks["solutions", py] = python_file(p, info, function(p, p["solution"]))
        checks["solutions", cc] = cpp_file(p, info, MORE[slug]["answer"])
        if p["slow"]: checks["slow", py] = python_file(p, info, function(p, p["slow"]))
        if MORE[slug]["slow"]: checks["slow", cc] = cpp_file(p, info, MORE[slug]["slow"])
        wrong = [function(p, answer) for answer in p["wrong"]] + [answer for name, ok, answer in reviewed if name == info["stem"] and not ok]
        right = [answer for name, ok, answer in reviewed if name == info["stem"] and ok]
        for folder, answers in (("wrong", wrong), ("right", right)):
            for i, answer in enumerate(answers, 1):
                checks[folder, f"{info['stem']}_{i}.py"] = python_file(p, info, answer)
            for i, answer in enumerate(MORE[slug][folder], 1):
                checks[folder, f"{info['stem']}_{i}.cpp"] = cpp_file(p, info, answer)
    earlier = remember(here, files) if not only else {}
    for folder in ("python", "cpp", "solutions", "slow", "wrong", "right"):
        shutil.rmtree(os.path.join(out, folder), ignore_errors=True)
    for (folder, file), text in (files | checks).items():
        path = os.path.join(out, folder, file)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as open_file:
            open_file.write(text)
    if not only:
        rows = lambda found: ",\n".join("    " + json.dumps(item) for item in found)
        items = [dict(title=questions[slug]["title"], file=stem(slug), difficulty=questions[slug]["difficulty"], url=f"https://leetcode.com/problems/{slug}") for slug in slugs]
        listed = [dict(name=name, problems=[[stem(q["slug"]), q["topic"]] for q in found]) for name, found in lists.items()]
        with open(os.path.join(here, "problems.json"), "w") as open_file:
            open_file.write('{\n  "problems": [\n' + rows(items) + '\n  ],\n  "lists": [\n' + rows(listed) + "\n  ]\n}\n")
        with open(os.path.join(here, "files.rs"), "w") as open_file:
            open_file.write("// Written by build.py.\n&[\n")
            for slug in slugs:
                names = [f'include_str!("{folder}/{file}")' for folder, end in (("python", "py"), ("cpp", "cpp")) for file in (f"{stem(slug)}.{end}", f"tests/test_{stem(slug)}.{end}")]
                open_file.write(f"    [{', '.join(names)}],\n")
            open_file.write("]\n")
    print(f"{len(slugs)} problems, {sum(counts)} tests in each language, at least {min(counts)} each")
    for slug, count in zip(slugs, counts):
        if count < (20 if not ALL[slug]["head"].startswith("class ") else 15): print("  few tests:", slug, count)
