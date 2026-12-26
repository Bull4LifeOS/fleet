"""The settings file: lines of NAME=value read into a dict and written back."""
import re

_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_GIVEN = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}   # what a backslash gives inside " "


def read(text):
    """(settings, problems) of the text; every problem names its line and never a value."""
    settings = {}
    problems = []
    for number, raw in enumerate(text.split("\n"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue                                # empty or a remark: nothing
        if line.startswith("export "):
            line = line[7:].strip()                 # export may stand in front
            if not line or line.startswith("#"):
                continue
        if "=" not in line:
            problems.append(f"line {number}: no = in it")
            continue
        name, _, rest = line.partition("=")
        name = name.strip()
        if not _NAME.fullmatch(name):
            problems.append(f"line {number}: not a name")
            continue
        value, after, problem = _value(rest)
        if problem:
            problems.append(f"line {number}: {problem}")
            continue
        after = after.strip()
        if after and not after.startswith("#"):     # after a quote: spaces or a remark
            problems.append(f"line {number}: text after the quoted value")
            continue
        settings[name] = value                      # a name twice: the last one counts
    return settings, problems


def write(settings):
    """The settings as text, one sorted line a name; a wrong name raises ValueError."""
    lines = []
    for name in sorted(settings):
        if not _NAME.fullmatch(name):
            raise ValueError(f"{name!r} is not a name")
        lines.append(f"{name}={_written(settings[name])}\n")
    return "".join(lines)


def _value(rest):
    """(value, what follows, problem) of the text behind the sign."""
    bare = rest.rstrip()                            # its spaces in front still tell a remark from a value: X= #a
    rest = bare.lstrip()
    if rest.startswith("'"):                        # single quotes: the value as it is
        end = rest.find("'", 1)
        if end < 0:
            return "", "", "the ' does not close"
        return rest[1:end], rest[end + 1:], None
    if rest.startswith('"'):                        # double quotes: \n \t \" \\ given, any other backslash stays
        out = []
        i = 1
        while i < len(rest):
            sign = rest[i]
            if sign == "\\" and i + 1 < len(rest):
                out.append(_GIVEN.get(rest[i + 1], "\\" + rest[i + 1]))
                i += 2
            elif sign == '"':
                return "".join(out), rest[i + 1:], None
            else:
                out.append(sign)
                i += 1
        return "", "", 'the " does not close'
    cut = bare.find(" #")                           # a # with a space in front ends the value
    if cut >= 0:
        bare = bare[:cut]
    return bare.strip(), "", None


def _written(value):
    """The value as it stands on its line, quoted only when it must be."""
    if value and (value != value.strip() or value[0] in "'\"" or " #" in value or "\n" in value):
        body = value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t")
        return f'"{body}"'
    return value
