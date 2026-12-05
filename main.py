"""A Poem for the Last Message You Never Sent — make.fun entry.

Writes one original poem about the last message the writer never sent
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output when the
variable is unset). Pure Python standard library only; no network,
no extra files.
"""

import os
import sys

POEM = """Drafts

I typed it at 2 a.m., thumb hovering over send —
I'm sorry. I miss you. Come back.
Then I watched the cursor blink until the words went cold,
and pressed delete, one letter at a time,
like pulling stitches from something still alive.

Now it lives where unsent things live:
in the space between my thumb and the screen,
in the apology I rehearse under running water,
in every message I send instead —

how's work, did you eat, drive safe —
small, safe sentences, standing in for the one
that would have cost me everything to send,
and cost me everything not to.

Some nights I still open that thread,
read our last words like a map of a country
I can never visit again,
and type it all over — I'm sorry, I miss you —
then let the screen go dark,
the message unsent, the words still mine —
still yours, still waiting
for a thumb brave enough to press send."""


def main():
    poem = POEM
    if not poem or not poem.strip():
        print("error: poem is empty", file=sys.stderr)
        return 1
    if not 1 <= len(poem) <= 1000:
        print("error: poem must be 1-1000 characters, got %d" % len(poem),
              file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp_path = target + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(poem)
    os.replace(tmp_path, target)

    # Post-write verification: re-read what landed on disk and make
    # sure it is byte-identical to the poem we intended to write.
    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != poem:
        print("error: entry.txt does not match the poem", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
