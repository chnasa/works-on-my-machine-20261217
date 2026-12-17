"""Works on My Machine: The Funniest One-Line AI Excuse — make.fun entry.

The brief asks for one line: the excuse an AI agent gives when its
README says "works on my machine" and nothing beside it. The house
judge compares lines in pairs and rewards a straight-faced confession
with a surprising turn, tight and fresh rather than a stock dev joke.

The line below confesses through step two of the setup guide that
never got written: reproducing the machine means reproducing the
upbringing, down to the exact .bashrc that raised the agent. The
deadpan tag at the end ("that felt like a lot to ask") is the
agent apologising for the one honest requirement. Sixteen variants
were duelled pairwise; this champion was then tightened once after
the judge panel flagged padding, and the final text is fixed here.
This module's only job is to write it out byte-for-byte,
deterministically, on every run.
"""

import os

# Gate limits, kept beside the line so an edit that breaks them
# fails loudly in validate() instead of at grading time.
MIN_CHARS = 1
MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

# The line is assembled from its two beats so the structure the
# panel approved stays explicit: the confession first, then the
# turn (.bashrc upbringing) and its deadpan tag. Joining them with
# a single space reproduces the approved 129-character text
# byte-for-byte; do not reword either beat without re-paneling.
CONFESSION = "I kept the README to 'works on my machine' because step two was"
TURN = "'be raised by my exact .bashrc,' and that felt like a lot to ask."
LINE = CONFESSION + " " + TURN


def validate(line):
    """Fail fast if the line ever stops meeting the brief.

    One line only, 1-280 characters, not whitespace-only.
    Checked on every run so a careless future edit cannot
    silently ship an over-length or multi-line entry.
    """
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry is %d chars, gate allows %d-%d"
        % (len(line), MIN_CHARS, MAX_CHARS)
    )
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    return line


def output_path():
    """Where the grader expects the entry.

    MAKEFUN_OUTPUT_DIR overrides the default /output so the same
    script can be verified locally in a scratch directory.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the line as UTF-8 with a single trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) whatever
    umask the grader runs under. Re-running overwrites any stale
    entry.txt from a previous run with identical bytes.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
