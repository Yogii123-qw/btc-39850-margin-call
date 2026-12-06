"""One definite Bitcoin price call for 8 December.

The target sits at the Monday Asia open.
That is before the US spot ETF session.
Weekend margin calls can force long sales.
Thin Asia bids may not absorb that flow.
So the call sits under the crash low.
One dollar price carries the whole view.
One sentence carries the mechanism behind it.
The program fetches nothing while it runs.
No account or key is needed to run it.
Every run writes the exact same bytes.
The gate file is the only output made.
A trailing newline ends the single line.
"""

import os

CALL = (
    "$39,850. Asia opens Monday with no US spot-ETF bid yet, so "
    "weekend margin calls cascade leveraged longs through the crash "
    "low before dip buyers can absorb forced selling.\n"
)


def output_path():
    """Return where the gate file belongs.

    A mounted output folder wins when present.
    Otherwise the current folder is used.
    That keeps local runs simple to inspect.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the call once, then stop."""
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
