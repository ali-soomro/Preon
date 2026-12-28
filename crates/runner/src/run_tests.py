"""Runs the tests in one file and reports each result as a line of JSON.

Usage: run_tests.py FILE MARKER [OTHER]. OTHER is the file that the tests are for, if its own tests should run too.
Needs nothing beyond Python itself.
"""
import ast
import asyncio
import contextlib
import inspect
import io
import json
import os
import sys
import threading
import time
import traceback
import types
import unittest

# A process that a test starts imports this file again, only to find its own way around.
is_main = __name__ == "__main__"
path, marker = sys.argv[1:3] if is_main else ("", "")
# Tests in a folder of their own can import what's next to that folder.
folders = [os.path.dirname(path)]
if os.path.basename(folders[0]) == "tests":
    folders.append(os.path.dirname(folders[0]))
# Deep recursion is normal in these answers. Endless recursion still ends quickly.
sys.setrecursionlimit(10_000)
# Half an emoji can't be sent, so it becomes a question mark.
events = os.fdopen(os.dup(1), "w", encoding="utf-8", errors="replace")
# Two threads can send something.
sending = threading.Lock()
results = 0
# What the running test has printed so far, and since when.
running = None
# Where the running test's code is: a file, and the first and last line inside the test.
source = None
# The same for every function in the files with tests, by file and first line.
bodies = {}
# The first and last line of every simple statement, by file.
statements = {}


def send(**event):
    with sending:
        events.write("\n" + marker + json.dumps(event, ensure_ascii=False) + "\n")
        events.flush()


def send_result(name, status, output, millis, message="", file=None, line=None, left=None, right=None, at=None):
    global results
    results += 1
    # Everything has a limit, so that a result always fits on one line the editor can read.
    send(event="result", name=name[:500], status=status, output=output.getvalue(), millis=millis,
         message=message[:5000], source=source, at=at, file=file, line=line, left=left, right=right)


def send_printed(after):
    """A test that never ends is stopped from outside, so what it printed is sent before that."""
    sent = None
    while True:
        now = running
        left = after if now is None else now[1] + after - time.perf_counter()
        # Again whenever there's more, until the end.
        if now is not None and left <= 0 and (now[0], now[0].tell()) != sent:
            sent = now[0], now[0].tell()
            send(event="printed", output=now[0].getvalue())
        time.sleep(min(max(left, 0.05), after / 4))


def show(value):
    try:
        text = repr(value)
    except Exception as error:
        text = f"<can't be shown: {error!r}>"
    return text if len(text) <= 2000 else text[:2000] + "…"


class NotEqual(AssertionError):
    pass


def check_equal(left, right, message):
    if left == right:
        return
    error = NotEqual(*([message()] if message else []))
    error.sides = show(left), show(right)
    raise error


class ShowBothSides(ast.NodeTransformer):
    """Turns `assert a == b` into a check that remembers both values."""

    def visit_Assert(self, node):
        test = node.test
        if not (isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.Eq)):
            return node
        # These only work inside the function they're written in, not in a helper.
        if node.msg and any(isinstance(part, (ast.Await, ast.Yield, ast.YieldFrom, ast.NamedExpr)) for part in ast.walk(node.msg)):
            return node
        none = ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[])
        message = ast.Lambda(args=none, body=node.msg) if node.msg else ast.Constant(value=None)
        call = ast.Call(
            func=ast.Name(id="__editor_check_equal__", ctx=ast.Load()),
            args=[test.left, test.comparators[0], message],
            keywords=[],
        )
        return ast.fix_missing_locations(ast.copy_location(ast.Expr(value=call), node))


class Output(io.StringIO):
    """Keeps what a test prints, up to a limit."""

    def __init__(self):
        global running
        super().__init__()
        running = self, time.perf_counter()

    def write(self, text):
        super().write(text[:max(0, 100_000 - self.tell())])
        return len(text)


def failure(error):
    # The last place that's yours, instead of deep inside Python's own files.
    file = line = at = None
    for frame, number in traceback.walk_tb(error.__traceback__):
        # The line of the test itself, which can be waiting for the answer that crashed.
        if source and frame.f_code.co_filename == source[0] and source[1] <= number <= source[2]:
            # All of it, if it's written over several lines.
            around = [(last - first, last) for first, last in statements[source[0]] if first <= number <= last]
            at = min(around)[1] if around else number
        if os.path.dirname(frame.f_code.co_filename) in folders:
            file, line = frame.f_code.co_filename, number
    if isinstance(error, SyntaxError) and os.path.dirname(error.filename or "") in folders:
        file, line = error.filename, error.lineno
    left, right = getattr(error, "sides", (None, None))
    name, text = type(error).__name__, str(error)
    if isinstance(error, NotEqual):
        message = text or "The two sides aren't equal"
    elif isinstance(error, AssertionError):
        message = text or "The assertion is false"
    else:
        message = f"{name}: {text}" if text else name
    return dict(message=message, file=file, line=line, left=left, right=right, at=at)


def call(function):
    result = function()
    if inspect.iscoroutine(result):
        asyncio.run(result)
    elif asyncio.isfuture(result):
        # Such as from asyncio.gather. It belongs to a loop already.
        result.get_loop().run_until_complete(result)
    elif inspect.isawaitable(result):
        async def rest():
            await result
        asyncio.run(rest())
    elif inspect.isgenerator(result) or inspect.isasyncgen(result):
        # Its body hasn't run at all, so it mustn't count as passed.
        raise TypeError("this test uses yield, which isn't supported. Use a loop with assert instead")


def hook(owner, name, *argument):
    """Runs setup or teardown code, if there is any."""
    function = getattr(owner, name, None)
    if callable(function):
        # Some take the thing they're preparing, and some take nothing.
        call(lambda: function(*argument[:len(needs_arguments(function))]))


def shared(name, owner, *argument):
    """Setup or teardown for several tests. It's only worth showing if it fails."""
    global source
    source = None
    output, started = Output(), time.perf_counter()
    try:
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            hook(owner, name.split(".")[-1], *argument)
        return True
    except BaseException as error:
        send_result(name, "failed", output, (time.perf_counter() - started) * 1000, **failure(error))
        return False


def first_line(node):
    return min([node.lineno] + [decorator.lineno for decorator in getattr(node, "decorator_list", [])])


def place(function):
    """Where a test's code is, for showing it."""
    code = getattr(inspect.unwrap(function), "__code__", None)
    return bodies.get((code.co_filename, code.co_firstlineno)) if code else None


def run(name, test, function):
    global source
    source = place(function)
    send(event="start", name=name, source=source)
    output, started, problem, skipped = Output(), time.perf_counter(), None, None
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
        try:
            test()
        except unittest.SkipTest as reason:
            skipped = str(reason) or "skipped"
        except BaseException as error:  # Even exit() must not end the whole run.
            problem = failure(error)
    status = "failed" if problem else "skipped" if skipped is not None else "passed"
    millis = (time.perf_counter() - started) * 1000
    send_result(name, status, output, millis, **(problem or dict(message=skipped or "")))


class Reporter(unittest.TestResult):
    """Reports unittest's tests as they run, all in one go, so shared setup runs once."""

    def __init__(self):
        super().__init__()
        self.reset()

    def reset(self):
        global source
        source = None
        self.running, self.error, self.reason = None, None, None
        self.output, self.started = Output(), time.perf_counter()

    def startTest(self, test):
        super().startTest(test)
        self.reset()
        global source
        self.running = f"{type(test).__name__}.{test._testMethodName}"
        source = place(getattr(test, test._testMethodName))
        self.before = sys.stdout, sys.stderr
        sys.stdout = sys.stderr = self.output
        send(event="start", name=self.running, source=source)

    def stopTest(self, test):
        super().stopTest(test)
        sys.stdout, sys.stderr = self.before
        self.finish(self.running)

    def finish(self, name):
        millis = (time.perf_counter() - self.started) * 1000
        if self.error:
            send_result(name, "failed", self.output, millis, **failure(self.error))
        else:
            send_result(name, "passed" if self.reason is None else "skipped", self.output, millis, self.reason or "")
        self.reset()

    def keep(self, test, error=None, reason=None):
        self.error, self.reason = self.error or error, reason
        # Problems in setUpClass and the like don't belong to a test that's running.
        if self.running is None:
            self.finish(str(test))

    def addFailure(self, test, error):
        self.keep(test, error[1])

    def addError(self, test, error):
        self.keep(test, error[1])

    def addSubTest(self, test, subtest, error):
        if error:
            self.keep(test, error[1])

    def addSkip(self, test, reason):
        self.keep(test, reason=reason or "skipped")

    def addExpectedFailure(self, test, error):
        pass

    def addUnexpectedSuccess(self, test):
        self.keep(test, AssertionError("This test was expected to fail, but it passed"))


def needs_arguments(function):
    kinds = inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD
    return [p.name for p in inspect.signature(function).parameters.values()
            if p.default is p.empty and p.kind not in kinds]


def plain(function):
    missing = needs_arguments(function)
    if missing:
        raise TypeError(f"this test expects {', '.join(missing)}, but only tests without arguments are supported")
    call(function)


def function_test(module, function):
    def test():
        hook(module, "setup_function", function)
        try:
            plain(function)
        finally:
            hook(module, "teardown_function", function)
    return test


def method_test(cls, name):
    def test():
        thing = cls()
        hook(thing, "setup_method", getattr(thing, name))
        try:
            plain(getattr(thing, name))
        finally:
            hook(thing, "teardown_method", getattr(thing, name))
    return test


def test_methods(cls):
    """Includes inherited ones, in the order they're written."""
    names = {}
    for base in reversed(cls.__mro__):
        names.update(dict.fromkeys(name for name in vars(base) if name.startswith("test")))
    return [name for name in names if callable(getattr(cls, name))]


def load(file):
    module = types.ModuleType(os.path.splitext(os.path.basename(file))[0])
    module.__file__ = file
    module.__editor_check_equal__ = check_equal
    sys.modules[module.__name__] = module
    with open(file, "rb") as text:
        tree = ast.parse(text.read(), file)
    simple = ast.Assert, ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Expr, ast.Return, ast.Raise, ast.Delete
    statements[file] = [(node.lineno, node.end_lineno) for node in ast.walk(tree) if isinstance(node, simple)]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            bodies[file, first_line(node)] = [file, first_line(node.body[0]), node.end_lineno]
    exec(compile(ShowBothSides().visit(tree), file, "exec", dont_inherit=True, optimize=0), module.__dict__)
    return module


def main():
    sys.path[:1] = folders
    sys.argv = [path] + sys.argv[3:]
    output, modules = Output(), []
    try:
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            # The other one first, so that importing it finds the same one.
            for file in sys.argv[1:] + [path]:
                modules.insert(0, load(file))
    except BaseException as error:
        send_result("Loading the file", "failed", output, 0, **failure(error))
        return
    sys.argv = [path]
    for module in modules:
        run_module(module)


def call_test_method(case, method):
    """unittest ignores what a method gives back, so it never runs the body of a generator or, in most cases, of an async method."""
    if not isinstance(case, unittest.IsolatedAsyncioTestCase):
        return call(method)
    result = case._callMaybeAsync(method)
    if inspect.isawaitable(result):
        async def rest():
            await result
        # In the same event loop as asyncSetUp. Before Python 3.11, unittest does this itself.
        case._asyncioRunner.run(rest(), context=case._asyncioTestContext)
    else:
        call(lambda: result)


# For the classes, because a test that's sent to another process can't take a function along.
unittest.TestCase._callTestMethod = unittest.IsolatedAsyncioTestCase._callTestMethod = call_test_method


def run_module(module):
    cases = unittest.TestSuite()
    found = []
    for name, thing in list(module.__dict__.items()):
        # Skip anything imported from elsewhere.
        if getattr(thing, "__module__", None) != module.__name__:
            continue
        if inspect.isclass(thing) and issubclass(thing, unittest.TestCase):
            cases.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(thing))
        elif inspect.isclass(thing) and name.startswith("Test") or inspect.isfunction(thing) and name.startswith("test"):
            found.append((name, thing))
    if found and shared("setup_module", module, module):
        for name, thing in found:
            if inspect.isfunction(thing):
                run(name, function_test(module, thing), thing)
            elif shared(f"{name}.setup_class", thing):
                for method in test_methods(thing):
                    run(f"{name}.{method}", method_test(thing, method), getattr(thing, method))
                shared(f"{name}.teardown_class", thing)
        shared("teardown_module", module, module)
    if cases.countTestCases():
        with contextlib.redirect_stdout(Output()), contextlib.redirect_stderr(Output()):
            cases.run(Reporter())


if is_main:
    limit = float(os.environ.pop("EDITOR_TEST_LIMIT", 0))
    if limit:
        threading.Thread(target=send_printed, args=[limit * 0.8], daemon=True).start()
    main()
    send(event="end", results=results)
    events.flush()
    # Threads left behind by a test mustn't keep the run going.
    os._exit(0)
