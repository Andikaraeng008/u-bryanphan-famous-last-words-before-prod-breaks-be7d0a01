"""Write the Famous Last Words Before Prod Breaks one-liner entry.

Stdlib only and deterministic: the same 80-character line is written
to /output/entry.txt on every run.
"""

import os

ENTRY = "Good news: I deleted the 'unused' env var prod was quietly using for everything."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
