"""Write the pillow's alibi to entry.txt.

The pillow stands accused of making its owner late and
is testifying in its own defence. Fixed text, written
identically on every run.
"""

import os

# Courtroom framing: the alarms, the snoozing, and then
# the getaway-car twist that closes the defence.
TESTIMONY = "Your Honor, he set three alarms, "
CONDUCT = "snoozed all three, "
TWIST = "and used me as the getaway car."
ENTRY_TEXT = TESTIMONY + CONDUCT + TWIST  # 83 chars, cap 160


def destination_folder():
    """Folder the runner assigned for entry.txt."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = destination_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)
    # Read back and compare; a partial write would sink
    # the entry at the character gate, so catch it here.
    with open(path, encoding="utf-8") as stream:
        saved = stream.read()
    assert saved == ENTRY_TEXT, "entry.txt was written incompletely"
    print(f"alibi filed: {len(saved)} characters")


if __name__ == "__main__":
    main()
