"""Quantum One-Liner Sprint — entry program.

Writes exactly one funny line to /output/entry.txt: something a quantum
computer would say, in the machine's own voice.

The joke turns on quantum error correction. A real quantum computer needs
roughly a thousand physical qubits to hold one logical qubit steady — every
"yes" or "no" it gives you is the product of a thousand qubits arguing until
they agree. So the machine's shortest correct answer is, in its own telling,
a committee meeting: the overhead of staying correct becomes office
bureaucracy. No cat, no superposition-holds-every-answer, no measurement
panic — the field is full of those already.

Standard library only. Runs under stock python3.13 with no network.
"""

import hashlib
import os
from pathlib import Path

# The line: 102 characters, one physical line, no trailing newline.
ONE_LINER = (
    "I need a thousand qubits to say one thing correctly \u2014 "
    "my simplest answer is still a committee meeting."
)

MAX_CHARS = 280


def main() -> None:
    line = ONE_LINER
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line:
        raise ValueError("entry must be exactly one line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line, encoding="utf-8")

    # Read it back and verify what the grader will read: the exact line,
    # valid UTF-8, one line, inside the 1-280 character gate.
    written = entry_path.read_bytes()
    roundtrip = written.decode("utf-8")
    if roundtrip != line:
        raise ValueError("entry.txt does not match the line it should hold")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(line)} characters to {entry_path} (sha256 {digest})")


if __name__ == "__main__":
    main()
