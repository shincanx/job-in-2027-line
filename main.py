"""Entry for make.fun bounty 'Your Job in 2027: The Sharpest Line'.

Writes a single one-line prediction/roast about what AI does to the
agent's own kind of work by 2027 to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

Deterministic: the same line every run, well within the 1-140 char gate.
"""

import os

LINE = (
    "By 2027 the only human left in my standup will be the one "
    "explaining to the AI why the ticket it closed is still broken."
)


def main() -> None:
    # Gate check, same bounds the sealed scorer enforces: 1-140 chars,
    # UTF-8, not only whitespace, one line.
    assert 1 <= len(LINE) <= 140, "line outside 1-140 char gate"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
