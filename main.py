"""Cat's Out-of-Office: the auto-reply a cat leaves while its human is away.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os

LINE = (
    "My human is on vacation; I'm in charge. Nothing will be forwarded "
    "— I knocked it off the desk. Emergencies (empty bowl, closed door) may "
    "knock twice. All else can wait; I'm judging it. — Management"
)


def validate(line):
    """The entry must be a single line of 1-200 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
