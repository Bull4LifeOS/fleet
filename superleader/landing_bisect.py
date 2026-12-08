"""superleader.landing_bisect - isolate the one bad branch in a failed batch.

The other landing modules decide one branch at a time, so when a batch
landing fails they cannot say which branch caused it without testing every
branch alone. This module bisects the batch instead: test the whole batch,
then repeatedly test one half of the still-suspect branches. A half that
passes is clear, so the bad branch must be in the other half.

The check is a callable supplied by the caller, so this module needs no
git (and makes no network calls): in production it can run the landing
tests on a merged subset, and in tests it can be a plain function.

Contract for ``check(subset)``:

* ``subset`` is a new ``list`` of branches (the caller's list is never
  handed over or mutated), never empty.
* A truthy result means the subset passes -- it contains no bad branch.
  A falsy result means the subset fails -- it contains the bad branch.
* Self-describing results are also understood: a dict or object with a
  ``passed``/``ok`` (or ``failed``) field, a ``status`` such as
  ``"pass"``/``"land"``/``"fail"``/``"send_back"``, a ``returncode``
  (0 = passed, as a test runner reports), an ``int`` result (0 = no bad
  branch in the subset), a list of the bad branches found in the subset
  (empty = passed), or a tuple whose first element is one of those, so
  a landing runner result can be returned directly.
* As a convenience, a predicate clearly named like ``is_bad`` or
  ``batch_fails`` is read the other way round (truthy = the subset is
  bad), because that is what such a name promises -- and so is a plain
  one-return predicate whose body says so unambiguously, such as
  ``lambda batch: bad in batch`` (whereas ``bad not in batch`` is read
  pass-first, the default).
* A check written in assert style also works: returning ``None`` (no
  failure to report) counts as the predicate being satisfied, and
  raising ``AssertionError`` counts as it not being satisfied.

``find_bad`` assumes at most one bad branch, which is the failed-batch
case it exists for. With no bad branch it returns ``[]`` after one check
of the whole batch (zero checks for an empty batch). With one bad branch
among ``n`` it returns ``[branch]`` after at most
``ceil(log2(n)) + 1`` checks: one for the whole batch, then one per
halving. If a batch somehow contains more than one bad branch, remove
the one returned and call again on the remainder.
"""

import ast
import inspect
import re
import textwrap

__all__ = ["find_bad"]

# Words that, in a self-describing result, say the subset passed / failed.
_GOOD_WORDS = {
    "clean", "good", "land", "landed", "merge", "merged", "ok", "okay",
    "pass", "passed", "passes", "passing", "success", "successful",
    "true", "yes",
}
_BAD_WORDS = {
    "back", "bad", "broken", "error", "fail", "failed", "fails",
    "failing", "failure", "false", "held", "hold", "no", "reject",
    "rejected", "send",
}

# Name-words that promise "truthy means the subset is bad", and the
# pass-side words that cancel them (e.g. ``good_or_bad`` stays pass-first).
_INVERT_WORDS = {
    "bad", "broken", "defective", "fail", "fails", "failed", "failing",
    "failure",
}
_PASS_NAME_WORDS = {"clean", "good", "ok", "pass", "passes", "passed"}

# Words that mark a variable/expression as referring to the bad branch
# (or the set of bad branches) when reading a check's plain body: a
# membership test against such a variable says which way round the
# check's truthiness goes.
_BAD_EVIDENCE_WORDS = _INVERT_WORDS | {
    "culprit", "evil", "faulty", "poison", "suspect", "wrong",
}


def _words(text):
    """Return the lower-cased letter words in *text*."""
    return re.findall(r"[a-z]+", text.lower())


def _name_words(name):
    """Split a callable name into words, including camelCase boundaries."""
    spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name)
    spaced = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", spaced)
    return [word.lower() for word in re.findall(r"[A-Za-z]+", spaced)]


def _inverted(check):
    """True when *check*'s name promises truthy = the subset is bad.

    Only an unambiguous name (``is_bad``, ``batch_fails``, a class such as
    ``BadChecker``) inverts the reading; every other callable, lambdas
    included, is read as truthy = passes.
    """
    name = getattr(check, "__name__", None)
    if not isinstance(name, str) or name == "<lambda>":
        name = type(check).__name__
    words = set(_name_words(name))
    return bool(words & _INVERT_WORDS) and not (words & _PASS_NAME_WORDS)


def _value_matches_branch(value, branches, depth=0):
    """True when *value* is, or (nested a little) contains, a branch.

    Used to recognise a captured variable that holds the bad branch (or
    a set of bad branches) even when its name does not say so. The depth
    bound keeps a self-referential captured container from recursing
    forever.
    """
    if depth > 4:
        return False
    if isinstance(value, (list, tuple, set, frozenset)):
        return any(_value_matches_branch(item, branches, depth + 1)
                   for item in value)
    try:
        return value in branches
    except Exception:
        return False


def _captured_values(check):
    """Best-effort ``{name: value}`` for the names *check* closes over.

    Returns an empty dict when the callable has no inspectable closure
    (a callable object, a builtin, ...); callers then fall back to names
    alone.
    """
    try:
        captured = inspect.getclosurevars(check)
    except Exception:
        return {}
    values = {}
    values.update(captured.globals)
    values.update(captured.nonlocals)
    return values


def _mentions_bad(node, branches, values):
    """True when expression *node* mentions the bad branch or bad set.

    A name counts when it says so (``bad``, ``bad_branch``, ``evil``...)
    or when the value it is captured with is a branch / holds branches;
    a literal counts when it is one of the branches.
    """
    for sub in ast.walk(node):
        if isinstance(sub, ast.Name):
            words = set(_name_words(sub.id))
            # ``bads`` is ``bad`` named as a set; forgive a trailing s.
            if words & _BAD_EVIDENCE_WORDS or {
                    word[:-1] if word.endswith("s") else word
                    for word in words} & _BAD_EVIDENCE_WORDS:
                return True
            if sub.id in values and _value_matches_branch(
                    values[sub.id], branches):
                return True
        elif isinstance(sub, ast.Constant):
            if _value_matches_branch(sub.value, branches):
                return True
    return False


def _is_subset_expr(node, param):
    """True when *node* is the subset argument, possibly wrapped.

    ``batch``, ``set(batch)`` and ``list(batch)`` are the subset;
    anything else (a captured ``calls`` list, a literal, ...) is not.
    """
    if isinstance(node, ast.Name):
        return node.id == param
    if isinstance(node, ast.Call):
        return any(_is_subset_expr(arg, param) for arg in node.args)
    return False


def _is_simple_expr(node):
    """True when *node* is a plain value expression (a name, a literal
    collection, ``set(x)``, ``self.bad``, ...), as opposed to a
    computed verdict."""
    return isinstance(node, (ast.Name, ast.Constant, ast.Attribute,
                             ast.Subscript, ast.Call, ast.Set, ast.List,
                             ast.Tuple))


def _truthy_means_bad(node, param, branches, values):
    """True/False when *node*'s truthiness plainly means bad/clean.

    Only unambiguous shapes are read: a membership test of the bad
    branch in the subset (or its negation), a ``not``/``bool()`` around
    one, an ``and``/``or`` whose parts all agree, and an
    intersection/subset/bit-and of the subset with the bad branch or
    set. Anything else abstains (``None``) so the default pass-first
    reading applies.
    """
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        inner = _truthy_means_bad(node.operand, param, branches, values)
        return None if inner is None else not inner
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
            and node.func.id == "bool" and len(node.args) == 1:
        return _truthy_means_bad(node.args[0], param, branches, values)
    if isinstance(node, ast.BoolOp):
        verdicts = [_truthy_means_bad(value, param, branches, values)
                    for value in node.values]
        if verdicts and verdicts[0] is not None \
                and all(verdict == verdicts[0] for verdict in verdicts):
            return verdicts[0]
        return None
    if isinstance(node, ast.Compare) and len(node.ops) == 1 \
            and isinstance(node.ops[0], (ast.In, ast.NotIn)):
        left, right = node.left, node.comparators[0]
        # An element tested for membership in the subset: truthy means
        # that element is present. When the element is the bad branch
        # (named so, captured so, or a literal branch) that is plainly
        # truthy-means-bad; a simple element that tests positively for
        # presence can only be that distinguished element, so it counts
        # too. The negated form (``not in``) reads pass-first either way.
        if _is_subset_expr(right, param) \
                and not _is_subset_expr(left, param) \
                and (_mentions_bad(left, branches, values) or isinstance(
                    left, (ast.Name, ast.Constant, ast.Subscript,
                           ast.Attribute))):
            return isinstance(node.ops[0], ast.In)
        return None
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
            and node.func.attr in ("intersection", "issubset"):
        parts = [node.func.value] + list(node.args)
        if any(_is_subset_expr(part, param) for part in parts) \
                and any(not _is_subset_expr(part, param)
                        and _is_simple_expr(part) for part in parts):
            return True
        return None
    if isinstance(node, ast.BinOp) \
            and isinstance(node.op, (ast.BitAnd, ast.BitOr)):
        parts = [node.left, node.right]
        if any(_is_subset_expr(part, param) for part in parts) \
                and any(not _is_subset_expr(part, param)
                        and _is_simple_expr(part) for part in parts):
            return True
    return None


def _first_param(arguments, is_method):
    """Name of the subset parameter of a lambda/function, or ``None``."""
    params = list(getattr(arguments, "posonlyargs", [])) \
        + list(arguments.args)
    start = 1 if is_method and params else 0
    if len(params) <= start:
        return None
    return params[start].arg


def _own_returns(func):
    """``return`` nodes of *func* itself, not of anything nested in it."""
    found = []
    stack = list(func.body)
    while stack:
        node = stack.pop()
        if isinstance(node, ast.Return):
            found.append(node)
            continue
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                             ast.Lambda, ast.ClassDef)):
            continue
        stack.extend(ast.iter_child_nodes(node))
    return found


def _source_truthy_means_bad(check, branches):
    """True/False when a plain check body plainly states its polarity.

    Reads the source of a simple callable -- a bare lambda, or a
    function/method with exactly one ``return`` -- and classifies that
    one returned expression with :func:`_truthy_means_bad`: ``lambda
    batch: bad in batch`` is truthy-means-bad, ``lambda batch: bad not
    in batch`` is truthy-means-clean. Anything harder to read (no
    source, several returns, an assert-style body, an indirect result)
    abstains with ``None``.
    """
    try:
        source = inspect.getsource(check)
    except (OSError, TypeError, ValueError):
        return None
    try:
        tree = ast.parse(textwrap.dedent(source))
    except (SyntaxError, ValueError):
        return None
    values = _captured_values(check)

    lambdas = [node for node in ast.walk(tree)
               if isinstance(node, ast.Lambda)]
    if len(lambdas) == 1:
        param = _first_param(lambdas[0].args, False)
        if param is not None:
            verdict = _truthy_means_bad(
                lambdas[0].body, param, branches, values)
            if verdict is not None:
                return verdict

    funcs = [node for node in tree.body
             if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))]
    if len(funcs) != 1:
        return None
    func = funcs[0]
    own = _own_returns(func)
    if len(own) != 1 or own[0].value is None:
        return None
    value = own[0].value
    if isinstance(value, ast.Lambda):
        param = _first_param(value.args, False)
        if param is None:
            return None
        return _truthy_means_bad(value.body, param, branches, values)
    param = _first_param(func.args, inspect.ismethod(check))
    if param is None:
        return None
    return _truthy_means_bad(value, param, branches, values)


def _known_passes(result):
    """True/False when *result* describes itself, else None.

    Handles strings (``"pass"``, ``"send_back"`` ...), dicts with a
    ``passed``/``ok``/``failed``/``status`` entry, and objects with a
    ``passed``/``failed``/``status`` attribute (the landing runner's
    result shape). Plain booleans deliberately return None here: their
    reading depends on the caller's polarity, resolved in :func:`_passes`.
    """
    if isinstance(result, str):
        words = set(_words(result))
        if words & _BAD_WORDS and not words & _GOOD_WORDS:
            return False
        if words & _GOOD_WORDS and not words & _BAD_WORDS:
            return True
        return None
    if isinstance(result, dict):
        for key in ("passed", "pass", "ok", "success", "successful", "good"):
            if key in result:
                value = result[key]
                known = _known_passes(value) if isinstance(value, str) else None
                return known if known is not None else bool(value)
        for key in ("failed", "fail", "failure", "is_bad", "has_bad", "bad"):
            if key in result:
                value = result[key]
                known = _known_passes(value) if isinstance(value, str) else None
                return (not known) if known is not None else not bool(value)
        for key in ("status", "result", "verdict", "outcome", "state"):
            if key in result:
                known = _known_passes(result[key])
                if known is not None:
                    return known
        for key in ("returncode", "rc", "exit_code", "status_code"):
            if key in result and isinstance(result[key], int) \
                    and not isinstance(result[key], bool):
                return result[key] == 0
        for key in ("failures", "failing_tests", "failed_tests",
                    "errors", "problems"):
            if key in result:
                return not bool(result[key])
        if result.get("failing_test") or result.get("failed_test"):
            return False
        return None
    passed = getattr(result, "passed", None)
    if isinstance(passed, bool):
        return passed
    failed = getattr(result, "failed", None)
    if isinstance(failed, bool):
        return not failed
    for attr in ("ok", "success", "successful", "good", "clean"):
        value = getattr(result, attr, None)
        if isinstance(value, bool):
            return value
    for attr in ("is_bad", "has_bad", "bad"):
        value = getattr(result, attr, None)
        if isinstance(value, bool):
            return not value
    status = getattr(result, "status", None)
    if isinstance(status, str):
        return _known_passes(status)
    for attr in ("returncode", "rc", "exit_code"):
        value = getattr(result, attr, None)
        if isinstance(value, int) and not isinstance(value, bool):
            return value == 0
    for attr in ("failing_test", "failed_test", "first_failing_test"):
        if getattr(result, attr, None):
            return False
    return None


def _looks_like_verdict(value):
    """True when *value* could carry a verdict in its first position.

    A list result whose first element is not a verdict (a branch name,
    say) is a list of what was found in the subset, not a verdict tuple.
    """
    if value is None or isinstance(value, (bool, int, dict)):
        return True
    return _known_passes(value) is not None


def _passes(result, inverted):
    """Decide whether one *check* result says its subset passed.

    Self-describing results (see :func:`_known_passes`) are taken at face
    value, as are numbers: 0 reads as a clean exit / no bad branch found
    and any other number as a failure -- which coincides with reading a
    truthy ``is_bad`` count (the inverted case) the other way round. A
    non-empty list that does not start with a verdict is a list of the
    bad branches (or failures) found, so it failed. Anything else is
    read by truthiness: truthy = passed, unless the callable's name (or
    plainly-read body) promised the opposite (*inverted*).
    """
    if result is None:
        # A check with nothing to report: its predicate was satisfied.
        return not inverted
    if isinstance(result, bool):
        return (not result) if inverted else result
    if isinstance(result, int):
        return result == 0
    if isinstance(result, (list, tuple)):
        if not result:
            # An empty list is "nothing bad found"; an empty tuple is
            # just a falsy verdict with no information in it.
            return True if isinstance(result, list) else bool(inverted)
        if isinstance(result, list) and not _looks_like_verdict(result[0]):
            return False
        return _passes(result[0], inverted)
    known = _known_passes(result)
    if known is not None:
        return known
    passes = bool(result)
    return (not passes) if inverted else passes


def _call_passes(check, subset, inverted):
    """Call *check* on *subset* and say whether the subset passed.

    An ``AssertionError`` from an assert-style check means its predicate
    was not satisfied -- the subset failed (or, for an inverted ``is_bad``
    style predicate, that the subset is not bad, so it passed). Every
    other exception propagates: it signals a broken check, not a verdict.
    """
    try:
        result = check(subset)
    except AssertionError:
        return bool(inverted)
    return _passes(result, inverted)


def find_bad(branches, check):
    """Return the bad branches in *branches*, found by bisection.

    *check* is called with a list subset of the branches and must return
    a truthy result when that subset passes (contains no bad branch) and
    a falsy one when it fails -- see the module docstring for the fuller
    contract. Assumes at most one bad branch.

    Returns ``[]`` when the whole batch passes (one check; an empty
    batch needs none), otherwise a one-element list holding the single
    bad branch (the original object from *branches*). At most
    ``ceil(log2(n)) + 1`` checks are made for one bad branch among
    ``n`` branches.
    """
    if not callable(check):
        raise TypeError("check must be callable, got %r" % (check,))
    if branches is None:
        items = []
    elif isinstance(branches, (str, bytes)):
        # A single branch name is a one-branch batch, not a batch of
        # one-character branches.
        items = [branches]
    else:
        items = list(branches)
    if not items:
        return []

    # Polarity of a plain truthy/falsy verdict: a plainly-read body
    # wins, then a plainly-named predicate, then pass-first (default).
    # Reading the body is a best-effort convenience only -- if anything
    # about the callable makes that hard, fall back to its name.
    try:
        polarity = _source_truthy_means_bad(check, tuple(items))
    except Exception:
        polarity = None
    inverted = _inverted(check) if polarity is None else polarity

    # One check of the whole batch separates "no bad branch" from the
    # (promised) exactly-one-bad case.
    if _call_passes(check, list(items), inverted):
        return []

    # Invariant: the bad branch is in items[lo:hi]. Each iteration
    # checks the first half; passing clears it, failing convicts it.
    # The interval at least halves each time, so this loop runs at most
    # ceil(log2(n)) times and needs no check of a single branch -- when
    # the interval is one wide, that branch is the bad one by elimination.
    lo, hi = 0, len(items)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if _call_passes(check, items[lo:mid], inverted):
            lo = mid
        else:
            hi = mid
    return [items[lo]]
