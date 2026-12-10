#!/usr/bin/env python3
"""Generate ``docs/REFERENCE.md`` from the ``superleader`` modules.

The page is built only from each module's own docstring and the signatures
of its public functions and classes, so it cannot drift from the code
without ``--check`` failing. Run with no arguments to (re)write the page,
or with ``--check`` to verify the committed page and name the first
difference when it is out of date. ``--root PATH`` (or a positional PATH)
selects the tree containing ``superleader/`` and ``docs/``; without it the
tree is found from this script's own location, never from the caller's
working directory or ``PYTHONPATH``, so a copy of the tree in a temp
directory is the tree that gets checked.
"""

import ast
import importlib
import inspect
import sys
from pathlib import Path


def _first_paragraph(docstring):
    """Return the first paragraph of a docstring, whitespace collapsed."""
    if not docstring:
        return ""
    text = inspect.cleandoc(docstring)
    paragraph = []
    for line in text.splitlines():
        if not line.strip():
            break
        paragraph.append(line.strip())
    return " ".join(" ".join(paragraph).split())


def _signature_text(obj):
    """Return ``obj``'s signature, with a fallback for builtin subclasses.

    ``inspect.signature`` raises ``ValueError`` for some classes whose
    ``__init__`` comes from a builtin (for example exception subclasses),
    so fall back to that ``__init__`` without ``self``, and finally to a
    generic ``(*args, **kwargs)``. The fallback is fixed text, so the
    output stays deterministic.
    """
    try:
        return str(inspect.signature(obj))
    except Exception:  # noqa: BLE001 - any signature failure gets the fallback
        pass
    if inspect.isclass(obj):
        init = getattr(obj, "__init__", None)
        if init is not None:
            try:
                params = list(inspect.signature(init).parameters.values())
                if params and params[0].name in ("self", "cls"):
                    params = params[1:]
                return "(" + ", ".join(str(param) for param in params) + ")"
            except Exception:  # noqa: BLE001 - fall through to the generic form
                pass
    return "(*args, **kwargs)"


def _ast_entries(path):
    """Read ``__main__.py`` by parsing, since importing it runs the CLI.

    Returns ``(module_docstring, [(name, signature_text, docstring)])`` for
    the public functions and classes defined in the file.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    by_name = {}
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        if node.name.startswith("_"):
            continue
        if isinstance(node, ast.ClassDef):
            args = ", ".join(ast.unparse(base) for base in node.bases)
            signature = "(" + args + ")"
        else:
            signature = "(" + ast.unparse(node.args) + ")"
        # A later definition replaces an earlier one, as at runtime
        # importing the module would keep only the last binding.
        by_name[node.name] = (node.name, signature, ast.get_docstring(node))
    entries = sorted(by_name.values(), key=lambda entry: entry[0])
    return ast.get_docstring(tree), entries


def _module_entries(module):
    """Return sorted ``(name, signature, docstring)`` for a module's publics.

    A public name is a function or class defined in this module (its
    ``__module__`` is this module), so imported helpers and stdlib names
    the module happens to import are not listed under it. Aliases the
    module assigns to its own functions are listed under the alias name.
    """
    entries = []
    for name, obj in vars(module).items():
        if name.startswith("_"):
            continue
        if getattr(obj, "__module__", None) != module.__name__:
            continue
        if inspect.isfunction(obj) or inspect.isclass(obj) or inspect.iscoroutinefunction(obj):
            entries.append((name, _signature_text(obj), obj.__doc__))
    entries.sort(key=lambda entry: entry[0])
    return entries


# Modules imported from a previously documented tree (helpers a
# documented module imports from the root) and that tree's sys.path
# entry, so a second build in one process cannot reuse either.
_tree_helper_modules = set()
_tree_root_text = None


def _record_tree_modules(root):
    """Remember non-``superleader`` modules loaded from ``root``."""
    for name, module in list(sys.modules.items()):
        if name == "superleader" or name.startswith("superleader."):
            continue
        module_file = getattr(module, "__file__", None)
        if not module_file:
            continue
        try:
            resolved = Path(module_file).resolve()
        except (OSError, RuntimeError, ValueError):
            continue
        if root in resolved.parents:
            _tree_helper_modules.add(name)


def _import_tree(root):
    """Purge cached ``superleader`` modules and import from ``root`` only.

    ``root`` goes first on ``sys.path`` and any already-loaded copy is
    dropped, so neither the caller's directory nor ``PYTHONPATH`` can
    substitute a different copy of the kit for the tree being checked.
    Helpers and the ``sys.path`` entry of a previously documented
    tree are dropped too, for the same reason.
    """
    global _tree_root_text
    for key in list(_tree_helper_modules):
        sys.modules.pop(key, None)
    _tree_helper_modules.clear()
    for key in [key for key in sys.modules if key == "superleader" or key.startswith("superleader.")]:
        del sys.modules[key]
    root_text = str(root)
    stale = {root_text, ""}
    if _tree_root_text is not None:
        stale.add(_tree_root_text)
    sys.path = [entry for entry in sys.path if entry not in stale]
    sys.path.insert(0, root_text)
    _tree_root_text = root_text


def _check_inside_tree(root, display, module_file):
    """Raise unless ``module_file`` resolves inside the tree at ``root``."""
    resolved = Path(module_file).resolve()
    if root not in resolved.parents:
        raise RuntimeError(
            "%s was loaded from %s, outside the tree being documented (%s)"
            % (display, resolved, root)
        )


def build_reference(root):
    """Return the reference page text for the tree at ``root``."""
    root = Path(root).resolve()
    package_dir = root / "superleader"
    if not package_dir.is_dir():
        raise FileNotFoundError("no superleader package directory under %s" % root)
    _import_tree(root)
    paths = sorted(package_dir.glob("*.py"), key=lambda path: path.name)
    lines = [
        "# SuperLeader reference",
        "",
        "Generated by `tools_dev/gen_reference.py` from the docstrings and signatures in "
        "`superleader/`. Do not edit this page by hand; run "
        "`python3 tools_dev/gen_reference.py` to regenerate it.",
        "",
    ]
    try:
        for path in paths:
            if path.stem == "__init__":
                display = "superleader"
                module = importlib.import_module("superleader")
                _check_inside_tree(root, display, module.__file__)
                module_doc = module.__doc__
                entries = _module_entries(module)
            elif path.stem == "__main__":
                display = "superleader.__main__"
                _check_inside_tree(root, display, path)
                module_doc, entries = _ast_entries(path)
            else:
                display = "superleader." + path.stem
                module = importlib.import_module(display)
                _check_inside_tree(root, display, module.__file__)
                module_doc = module.__doc__
                entries = _module_entries(module)
            lines.append("## `%s`" % display)
            lines.append("")
            lines.append(_first_paragraph(module_doc) or "*No module docstring.*")
            lines.append("")
            for name, signature, docstring in entries:
                lines.append("### `%s`" % name)
                lines.append("")
                content = "%s%s" % (name, signature)
                fence = "```"
                while fence in content:
                    fence += "`"
                lines.append(fence + "text")
                lines.append(content)
                lines.append(fence)
                lines.append("")
                lines.append(_first_paragraph(docstring) or "*No docstring.*")
                lines.append("")
    finally:
        _record_tree_modules(root)
    return "\n".join(lines).rstrip("\n") + "\n"


def _first_difference(expected, actual):
    """Describe the first line where ``expected`` and ``actual`` differ."""
    # keepends: a trailing-newline-only difference is a real
    # difference on its last line, not a phantom line past the end.
    expected_lines = expected.splitlines(keepends=True)
    actual_lines = actual.splitlines(keepends=True)
    for index, (want, got) in enumerate(zip(expected_lines, actual_lines), start=1):
        if want != got:
            return index, want, got
    if len(expected_lines) != len(actual_lines):
        index = min(len(expected_lines), len(actual_lines)) + 1
        want = expected_lines[index - 1] if index <= len(expected_lines) else "<end of generated page>"
        got = actual_lines[index - 1] if index <= len(actual_lines) else "<end of file>"
        return index, want, got
    index = len(expected_lines) + 1
    return index, "<end of generated page>", "<end of file>"


def _say(message):
    """Print a check verdict to both streams so either capture sees it."""
    print(message)
    print(message, file=sys.stderr)


def _default_root():
    """Return the tree holding this script, never the caller's cwd."""
    return Path(__file__).resolve().parents[1]


def main(argv=None):
    """Generate the reference page, or verify it with ``--check``."""
    args = list(sys.argv[1:] if argv is None else argv)
    check = False
    root = None
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--check":
            check = True
            index += 1
        elif arg == "--root":
            if index + 1 >= len(args) or not args[index + 1] or args[index + 1].startswith("-"):
                print("error: --root needs a path", file=sys.stderr)
                return 2
            if root is not None:
                print("error: duplicate root: %s" % args[index + 1], file=sys.stderr)
                return 2
            root = args[index + 1]
            index += 2
        elif arg.startswith("--root="):
            value = arg[len("--root="):]
            if not value:
                print("error: --root needs a path", file=sys.stderr)
                return 2
            if root is not None:
                print("error: duplicate root: %s" % value, file=sys.stderr)
                return 2
            root = value
            index += 1
        elif arg in ("-h", "--help"):
            print("usage: gen_reference.py [--check] [--root PATH]")
            return 0
        elif arg.startswith("-"):
            print("error: unknown option: %s" % arg, file=sys.stderr)
            return 2
        elif not arg:
            print("error: --root needs a path", file=sys.stderr)
            return 2
        elif root is None:
            root = arg
            index += 1
        else:
            print("error: unexpected argument: %s" % arg, file=sys.stderr)
            return 2
    root_path = Path(root).resolve() if root is not None else _default_root()
    try:
        expected = build_reference(root_path)
    except SystemExit as exc:
        print("error: a documented module exited with %r" % (exc.code,), file=sys.stderr)
        return 2
    except Exception as exc:  # syntax/import/runtime errors in the tree
        print("error: %s" % exc, file=sys.stderr)
        return 2
    page_path = root_path / "docs" / "REFERENCE.md"
    if check:
        if not page_path.is_file():
            first = expected.splitlines()[0] if expected.splitlines() else ""
            _say(
                "docs/REFERENCE.md is missing (first difference at line 1):\n"
                "  expected: %r\n  actual:   %r" % (first, "<missing file>")
            )
            return 1
        try:
            actual = page_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            _say("docs/REFERENCE.md is unreadable: %s" % exc)
            return 1
        if actual == expected:
            print("docs/REFERENCE.md is up to date")
            return 0
        line, want, got = _first_difference(expected, actual)
        _say(
            "docs/REFERENCE.md is out of date (first difference at line %d):\n"
            "  expected: %r\n  actual:   %r\n"
            "Run python3 tools_dev/gen_reference.py to regenerate it." % (line, want, got)
        )
        return 1
    try:
        # Encode before opening the page, so an unencodable page
        # leaves the existing REFERENCE.md untouched.
        data = expected.encode("utf-8")
        page_path.parent.mkdir(parents=True, exist_ok=True)
        page_path.write_bytes(data)
    except (OSError, UnicodeError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    print("wrote %s" % page_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
