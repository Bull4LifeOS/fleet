"""python sl.py <verb> ...   or   python -m superleader <verb> ... (cwd = scripts/)."""
import pathlib
import sys

from . import brief_lint, queue, retro, status

USAGE = "usage: sl.py lint FILE | rank FILE | retro FILE | status [--root DIR]"


def _read(path):
    return pathlib.Path(path).read_text(encoding="utf-8")


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] not in ("lint", "rank", "retro", "status"):
        print(USAGE)
        return 2
    verb = a[0]
    if verb == "status":
        root = a[a.index("--root") + 1] if "--root" in a and a.index("--root") + 1 < len(a) else pathlib.Path(__file__).resolve().parents[2]
        r = status.check(root)
        print("\n".join(status.render(r)))
        return 1 if r["missing"] else 0
    if len(a) < 2:
        print(USAGE)
        return 2
    try:
        text = _read(a[1])
    except OSError as e:
        print("cannot read %s: %s" % (a[1], e))
        return 2
    if verb == "lint":
        probs = brief_lint.lint(text)
        print("\n".join(probs) if probs else "clean")
        return 1 if probs else 0
    if verb == "rank":
        rows = queue.rank(queue.parse(text))
        if not rows:
            print("no rows with gain and cost found")
            return 1
        for r in rows:
            print("%s  %.2f  gain=%s cost=%s age=%s" % (r.get("id", "?"), queue.score(r), r.get("gain"), r.get("cost"), r.get("age", "-")))
        return 0
    res = retro.analyse(text)
    if not res:
        print("no corrections found (one per line: time | class | text)")
        return 1
    print("\n".join(retro.report(res)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
