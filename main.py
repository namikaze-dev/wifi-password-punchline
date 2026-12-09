"""Wi-Fi password punchline: the password is the error message.

The joke turns on one word. The house password is literally
"incorrect", so every mistyped login makes the router announce the
punchline itself: your password is incorrect. No setup beyond the
premise, no label telling the reader it is funny — the double meaning
does the work, and the line stays short enough to repeat to a friend
at the door. It also stays honest: the scene is the sticky note under
the router, the guest network everyone guesses, the reset nobody
wants to run. The program writes that one line to the entry file.
"""

import os

ENTRY = (
    "Our Wi-Fi password is 'incorrect' — when guests mistype it, "
    "the router confirms: 'Your password is incorrect.'"
)


def write_entry():
    """Write the punchline to /output/entry.txt (gate: 1-140 chars)."""
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
