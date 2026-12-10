"""Session Expired: The Autosave That Ghosted You.

A one-line program for the make.fun bounty
"Your Session Has Expired: The One-Line Version That Hurts".

It writes a single funny, painful expired-session notice to
<MAKEFUN_OUTPUT_DIR>/entry.txt (or /output when the variable is unset).
Standard library only, deterministic, no network, no secrets.
"""

import os

# The line itself: the expired-session notice, rewritten so the punchline
# lands on the very last words -- the autosave did not just fail, it
# walked out without saying goodbye.
LINE = "Your session has expired. Please log in again \u2014 your autosave gave up an hour ago and didn't even say goodbye."


def main() -> None:
    # Gate: exactly one line, 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Fail fast if the write did not land byte-exact: re-read the file and
    # refuse to exit cleanly on a truncated or mangled entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
