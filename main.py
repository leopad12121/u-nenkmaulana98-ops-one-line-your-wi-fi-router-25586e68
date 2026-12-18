"""Router confession entry.

Writes the chosen one-liner into the output folder and then
audits the file it just produced, so a bad write is caught here
rather than by the grader.
"""

import os
from pathlib import Path

CONFESSION = (
    "I die at 11:47 on purpose: after 3,912 'one last episode' lies, "
    "the microwave and I signed a pact — it hums, and I get one minute of peace."
)


def output_folder() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def emit() -> Path:
    target = output_folder() / "entry.txt"
    target.write_text(CONFESSION, encoding="utf-8")
    return target


def audit(target: Path) -> None:
    written = target.read_text(encoding="utf-8")
    assert "\n" not in written, "confession must stay on one line"
    assert written == written.strip(), "no padding around the confession"
    assert 1 <= len(written) <= 280, f"length {len(written)} breaks the gate"
    assert written == CONFESSION, "file on disk differs from the chosen line"
    print(f"audited entry.txt: {len(written)} characters, one line, gate satisfied")


if __name__ == "__main__":
    audit(emit())
