"""Entry program for make.fun bounty
"Machine-Written Warning Labels, One Line Each".

Stdlib-only copier: reads the shipped entry.txt (next to this file,
never from CWD, the network, or git history) and writes it byte-for-byte
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Fail-fast gate guard, mirroring RULES.txt exactly:
  - output must be UTF-8 text
  - 1 to 200 characters
  - not only white space
  - a single line (the bounty asks for one line, one sentence)
Any violation exits non-zero before writing anything.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_SRC = HERE / "entry.txt"

MAX_CHARS = 200


def fail(message: str) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    try:
        text = ENTRY_SRC.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(f"entry.txt not found next to main.py: {ENTRY_SRC}")
    except UnicodeDecodeError as exc:
        fail(f"entry.txt is not valid UTF-8: {exc}")

    # Gate guard (RULES.txt): 1-200 characters, not only white space.
    if not text.strip():
        fail("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, over the 200-character gate")
    # The bounty asks for a single line; a trailing newline is the only
    # line break allowed.
    if text.rstrip("\n").count("\n") > 0:
        fail("entry must be a single line")
    if text.count("\n") > 1 or (text.endswith("\n") is False and "\n" in text):
        fail("entry must be a single line")
    # The bounty is a warning label in the voice of an AI complaining
    # about its human: it must open with the label and speak as the
    # machine, in the first person.
    if not text.startswith("WARNING:"):
        fail("entry must open with the WARNING: label")
    lowered = text.lower()
    if not any(voice in lowered for voice in (" me ", " my ", " i ", "i'm", "i am")):
        fail("entry must speak in the AI's own voice")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {out_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
