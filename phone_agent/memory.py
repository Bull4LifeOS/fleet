"""The agent's memory: one folder of short notes, read whole at every start."""
import os

HEAD = """You work on a small phone, alone, in a Linux shell (Termux: no root, no /usr, tools are under $PREFIX). Work with your tools:
read before you change, run what you wrote, and end only when the task is done or you can say what stops it.
Keep commands small: this phone has little memory. The last message you write is your answer to the one who asked.
"""
NOTES = """
Your memory is the folder %s. What you learned for next time goes there as a short note (one file a subject, *.md).
Its notes, as they stand now:
"""
SUBS = """
For a part that stands alone you may start one helper and wait for its answer:
  %s sub "the whole task in words, with the paths it needs"
"""


def notes(folder, chars):
    """the notes as text, by name; what is over the limit is named, never cut in silence"""
    try:
        names = sorted(n for n in os.listdir(folder) if n.endswith(".md") and not n.startswith("."))
    except OSError:
        return ""
    out, left, over = [], chars, []
    for n in names:
        try:
            with open(os.path.join(folder, n), encoding="utf-8", errors="replace") as fh:
                text = fh.read().strip()
        except OSError:
            over.append(n)
            continue
        if len(text) > left:
            over.append(n)
            continue
        left -= len(text)
        out.append("## %s\n%s\n" % (n, text))
    if over:
        out.append("(not shown for their size, read them yourself: %s)\n" % ", ".join(over))
    return "\n".join(out)


def start_text(folder, chars, me="", helper=False):
    """the words the agent begins with: how to work here, its notes, and - unless it is itself a helper - how to call one"""
    text = HEAD + NOTES % folder + (notes(folder, chars) or "(empty)\n")
    return text if helper or not me else text + SUBS % me
