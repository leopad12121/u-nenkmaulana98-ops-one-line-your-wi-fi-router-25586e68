"""One Line: Your Wi-Fi Router Finally Confesses — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "I die at 11:47 on purpose: after 3,912 'one last episode' lies, the microwave and I signed a pact — it hums, and I get one minute of peace."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


def _verify_entry() -> None:
    """Read the written entry back and check the competition gate.

    The gate is one line of 1-280 characters: the router's confession.
    Verifying after the write catches a truncated or multi-line entry
    before grading, instead of trusting the write above blindly.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    lines = text.rstrip("\n").split("\n")
    assert len(lines) == 1, f"entry must be one line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= 280, f"entry length {len(lines[0])} outside 1-280"
    assert lines[0] == lines[0].strip(), "entry has leading/trailing whitespace"
    print(f"entry verified: {len(lines[0])} chars, one line, gate 1-280")


if __name__ == "__main__":
    main()
    _verify_entry()
