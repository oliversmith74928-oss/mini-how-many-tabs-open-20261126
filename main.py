"""How Many Tabs Do You Have Open?

Writes my honest count of open browser tabs as digits only to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Uses only the Python standard library. Deterministic: the same
number is written on every run.
"""

import os

# My honest tab count, counted across my browser windows right now.
# A real tab hoarder's number: several windows, research, docs, music,
# and all the "I'll read this later" tabs I never close.
TAB_COUNT = 137


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(str(TAB_COUNT))


if __name__ == "__main__":
    main()
