"""redact_keys.py - KEY-PRINT GUARD (forge's brief, row t_2611291707097010d8).

Text the admin typed may carry a key value: on 11-29 a correction message held an API key the admin pasted into chat, and a
probe printed the message verbatim. Rule 0.1 says a key is handled by its NAME only; nothing in the corrections path enforced
it because message text was treated as prose. This helper redacts key-shaped tokens BY SHAPE - no vault access, no knowledge
of any value, so it also catches a key the tool has never seen.

    from redact_keys import redact
    print(redact(admin_text))          # before printing or writing text the admin typed

Shapes: a provider-prefixed token (`sk-`, `ghp_`, `xoxb-`, `AIza`, `<name>-v1_`) and any 28+ character run mixing letters,
digits and `_`/`-` with no spaces. The replacement is `<REDACTED:bytes>` where bytes is the token's length.

Tests use made-up shapes only, never a real value: tools/test_redact_keys.py.
"""
import re

# A provider-prefixed token: the prefix names the family, the tail is long enough to be a secret, never a sentence.
# The boundaries are lookarounds, not \b: a base64url key may end in `-`, which \b would refuse to close.
_PREFIXED = re.compile(
    r'(?<![A-Za-z0-9_\-])(?:'
    r'sk-[A-Za-z0-9_\-]{16,}'          # OpenAI-style sk-...
    r'|gh[pousr]_[A-Za-z0-9_]{16,}'    # GitHub ghp_/gho_/...
    r'|xox[baprs]-[A-Za-z0-9\-]{10,}'  # Slack xoxb-...
    r'|AIza[0-9A-Za-z_\-]{20,}'        # Google API keys
    r'|[a-z][a-z0-9]{1,20}-v1_[A-Za-z0-9_\-]{12,}'   # <name>-v1_... provider keys
    r')(?![A-Za-z0-9_\-])')
# A long opaque token: 28+ chars, no spaces, and BOTH a letter and a digit so ordinary long words and prose are not hit.
_MIXED = re.compile(r'(?<![A-Za-z0-9_\-])(?=[A-Za-z0-9_\-]{28,}(?![A-Za-z0-9_\-]))'
                    r'(?=[A-Za-z0-9_\-]*[A-Za-z])(?=[A-Za-z0-9_\-]*[0-9])'
                    r'[A-Za-z0-9_\-]{28,}')


def redact(text):
    """`text` with every key-shaped token replaced by `<REDACTED:bytes>` (pure; a non-string is str()'d first)"""
    s = str(text if text is not None else '')
    if not s:
        return s

    def repl(m):
        return '<REDACTED:%d>' % len(m.group(0))

    s = _PREFIXED.sub(repl, s)
    s = _MIXED.sub(repl, s)
    return s
