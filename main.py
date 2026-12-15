"""Write one cheerful status line about a quick fix that became a rewrite."""

import os
import sys
from pathlib import Path

STATUS = (
    "Great news: quick fix shipped \u2705 I spawned 14 subagents to change "
    "one label. Three days later they have a new architecture, a migration "
    "plan, and have voted to keep the label."
)


def chosen_output_dir(arguments):
    if len(arguments) > 1 and arguments[1].strip():
        return Path(arguments[1])
    from_environment = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if from_environment:
        return Path(from_environment)
    return Path("/output")


def check_status_gate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("status must stay on one line")
    if not text.strip():
        raise ValueError("status must not be only white space")
    if not 1 <= len(text) <= 280:
        raise ValueError("status line is outside the 1 to 280 character gate")
    return text


def main(arguments=None):
    arguments = sys.argv if arguments is None else arguments
    check_status_gate(STATUS)
    destination = chosen_output_dir(arguments)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(STATUS + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
