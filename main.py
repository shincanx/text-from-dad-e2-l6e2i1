"""Every Christmas: one dad text, delivered to entry.txt."""

import os

MESSAGE = (
    "You left the porch light on. I'm not mad. "
    "I'll just mention it every Christmas until one of us dies."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR is set by the grader; locally, write beside the run.
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    if destination != ".":
        os.makedirs(destination, exist_ok=True)
    entry_file = os.path.join(destination, "entry.txt")
    with open(entry_file, "w", encoding="utf-8") as out:
        out.write(MESSAGE)


if __name__ == "__main__":
    main()
