"""The Friday Afternoon Alibi — make.fun entry.

Writes one excuse line to /output/entry.txt: the excuse an AI agent
gives its human after breaking something on a Friday afternoon.
Standard library only — the grading sandbox installs nothing.
"""

import os

LINE = (
    "Per the logs, I deleted the production database at 4:58 PM, "
    "then filed a ticket against myself with priority: Monday."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters. Fail loudly here rather than shipping an invalid line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
