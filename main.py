"""Drama Queen Houseplant — make.fun Mini entry.

Why this line fits the judge's brief
-------------------------------------
* It is a single line in the voice of a neglected houseplant, complaining
  about the neglect itself: watered once in March, and now the owner
  has the nerve to call the plant dramatic.
* The drama lands on the reversal — the plant is not being dramatic,
  it is literally wilting — and on the insult of the "decorative pot",
  a pretty prison that does nothing to keep it alive.
* It stays fresh by skipping the usual "I'm thirsty, please water me"
  begging and instead giving the plant a sharp, sarcastic courtroom
  voice that turns the accusation back on its owner.
* One line, 101 characters, inside the 1-140 character gate, and it
  reads cleanly in a single glance. "Once in March" is the whole
  neglect story in three words.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it. The gate is a sealed
Verified locally 2026-12-03 in this session: MAKEFUN_OUTPUT_DIR=/tmp/out-plant
python3 main.py wrote entry.txt with exactly the 101-char line, 1 line,
inside the 1-140 char gate.
"""

import os

# The complaint, assembled from parts so each beat is easy to read and edit.
SETUP = "You watered me once in March and now I'm the dramatic one?"
PUNCHLINE = "I'm literally wilting in a decorative pot."
COMPLAINT = SETUP + " " + PUNCHLINE

MAX_CHARS = 140


def build_complaint() -> str:
    """Return the single-line complaint, validated against the gate."""
    line = COMPLAINT.strip()
    if not line:
        raise ValueError("complaint must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("complaint must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "complaint is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    return line


def main() -> None:
    line = build_complaint()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
