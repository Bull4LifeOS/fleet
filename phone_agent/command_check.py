"""Which commands an agent may run by itself."""
import re

# A word in front that only sets a variable for the command that follows it, such as LANG=C.
SETTING = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=")
SUBSTITUTION = "command substitution with $( or ` is not allowed"
DOLLAR_QUOTE = "a quote with $ in front is not allowed: a backslash works in it, so it can end later than it seems"
UNFINISHED = "a lone backslash at the end leaves the command unfinished"


def check(command, allowed):
    """(True, "") when the command may run as written without asking a person, else (False, why).

    Every part between &&, ||, ; and | is looked at on its own: the program is the first
    word after settings such as NAME=value, and it has to stand in allowed exactly as it
    is written. Refused, too: a command put into another by $( or a backtick, a
    redirection with < or >, a single &, a line end, a group with ( or {, a quote that
    does not close or has $ in front, and a part without a program. Signs inside single quotes are only
    text; inside double quotes only $( and ` still work; a backslash makes the next
    letter plain text, outside quotes and in double quotes.
    """
    i, end = 0, len(command)
    in_single = in_double = False
    written, plain = [], []      # the word being read: as written, and with quotes read away
    program = None               # the program of the part being read, None until it is named

    def word_done():
        """The word is over: a setting in front waits, the first other word names the program."""
        nonlocal program
        if not written:
            return None
        as_written, as_text = "".join(written), "".join(plain)
        written.clear()
        plain.clear()
        if program is not None or SETTING.match(as_written):
            return None
        program = as_text
        if as_text not in allowed:
            return (False, f"the program {as_text!r} is not in the allowed list")
        return None

    def part_done():
        """The part is over: it has to have named a program, and the next part starts empty."""
        nonlocal program
        if program is None:
            return (False, "nothing to run: this part of the command has no program")
        program = None
        return None

    while i < end:
        c = command[i]
        if in_single:
            written.append(c)
            if c == "'":
                in_single = False
            else:
                plain.append(c)
            i += 1
        elif in_double:
            if c == '"':
                in_double = False
                written.append(c)
            elif c == "\\" and i + 1 < end:
                written.append(c)
                written.append(command[i + 1])
                plain.append(command[i + 1])
                i += 1
            elif c == "$" and command[i + 1 : i + 2] == "(":
                return (False, SUBSTITUTION)
            elif c == "`":
                return (False, SUBSTITUTION)
            else:
                written.append(c)
                plain.append(c)
            i += 1
        elif c == "\\":
            if i + 1 >= end:
                return (False, UNFINISHED)
            written.append(c)
            written.append(command[i + 1])
            plain.append(command[i + 1])
            i += 2
        elif c == "'":
            in_single = True
            written.append(c)
            i += 1
        elif c == '"':
            in_double = True
            written.append(c)
            i += 1
        elif c == "$" and command[i + 1 : i + 2] == "(":
            return (False, SUBSTITUTION)
        elif c == "$" and command[i + 1 : i + 2] in ("'", '"'):
            return (False, DOLLAR_QUOTE)
        elif c == "`":
            return (False, SUBSTITUTION)
        elif c in "<>":
            return (False, "redirection with < or > is not allowed")
        elif c in "(){}":
            return (False, "a group with ( ) or { } is not allowed")
        elif c == "&":
            if command[i + 1 : i + 2] != "&":
                return (False, "an & that is not part of && is not allowed")
            answer = word_done()
            if answer:
                return answer
            answer = part_done()
            if answer:
                return answer
            i += 2
        elif c in "|;":
            answer = word_done()
            if answer:
                return answer
            answer = part_done()
            if answer:
                return answer
            i += 2 if c == "|" and command[i + 1 : i + 2] == "|" else 1
        elif c in "\n\r":
            return (False, "a line end starts another command; send one command at a time")
        elif c in " \t":
            answer = word_done()
            if answer:
                return answer
            i += 1
        else:
            written.append(c)
            plain.append(c)
            i += 1

    if in_single or in_double:
        return (False, "a quote does not close")
    answer = word_done()
    if answer:
        return answer
    answer = part_done()
    if answer:
        return answer
    return (True, "")
