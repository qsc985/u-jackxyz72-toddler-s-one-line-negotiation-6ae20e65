"""Toddler's One-Line Negotiation — a make.fun program/v1 entry.

Writes one funny line, spoken by a toddler negotiating with a parent
over vegetables, to entry.txt in the output directory.
"""

import os

# The joke: the toddler weaponises the parent's own fairness rule.
# Taking turns is something grown-ups preach constantly, so the child
# applies it literally to the carrots — yesterday was my turn, today
# must be yours — and treats eating vegetables as a shared duty that
# rotates, not a personal obligation. The specific "three carrots"
# keeps it in a real child's accounting of the world.
LINE = (
    "Daddy, I ate three carrots yesterday, so today it's your turn "
    "to eat my three carrots — you said taking turns is fair."
)

assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
