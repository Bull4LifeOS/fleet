"""The masker: every secret in a log becomes [hidden], the names stay."""
import re

HIDDEN = "[hidden]"

WORD = r"[^\s,'\"]"     # one character of a log word: no blank, comma or quote in it

# a value that follows a secret's name and a = or a :
NAMED = re.compile(
    r"(?<![A-Za-z0-9])"                             # not in the middle of a word (monkey, tokens)
    r"((?:key|token|secret|password|authorization)" # the name, alone or at the end of a longer one
    r"[ \t]*['\"]?[ \t]*[=:][ \t]*)"                # the sign, maybe inside quotes ("access_token":)
    r"('([^']*)'|\"([^\"]*)\"|((?:bearer[ \t]+)?)(" + WORD + r"+))",
    re.I,
)

# the word after Bearer
BEARER = re.compile(r"\b(bearer[ \t]+)(" + WORD + r"+)", re.I)

# a word shaped like a token: a known prefix, then ten characters or more
KEYLIKE = re.compile(r"(?<![A-Za-z0-9])(?:github_pat_|ghp_|gho_|sk-|AIza|xox)" + WORD + r"{10,}")


def _after_name(m):
    """The name and sign of a NAMED match kept, its value made [hidden]."""
    if m.group(3) is not None:
        return m.group(1) + "'" + HIDDEN + "'"
    if m.group(4) is not None:
        return m.group(1) + '"' + HIDDEN + '"'
    return m.group(1) + m.group(5) + HIDDEN


def mask(text, known=()):
    """The text with every secret replaced by [hidden]; the names stay.

    A secret is a value of known with 6 characters or more, the value after
    a key, token, secret, password or authorization name and a = or a :, the
    word after Bearer, or a word shaped like a token.
    """
    for value in sorted((v for v in known if len(v) >= 6), key=len, reverse=True):
        text = text.replace(value, HIDDEN)
    text = NAMED.sub(_after_name, text)
    text = BEARER.sub(lambda m: m.group(1) + HIDDEN, text)
    return KEYLIKE.sub(HIDDEN, text)
