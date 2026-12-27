# SPDX-License-Identifier: MIT
"""The router's excuse at the exact moment a download dies at 99%.

Angle: bureaucratic smugness instead of the stock bill/microwave/sorry
jokes. The router's blinking light becomes a union-mandated blink break,
and the punch lands on the rescheduled last percent.
"""

EXCUSE = (
    "99% is where my union mandates a blink break. The last percent "
    "has been rescheduled — to whenever you stop watching the "
    "progress bar."
)

MAX_CHARS = 180


def compose() -> str:
    """Return the excuse as one validated line."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line length {len(line)} outside 1..{MAX_CHARS}")
    return line


def emit(line: str) -> str:
    """Write /output/entry.txt, with ./output/ as the fallback."""
    import os

    errors = []
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            destination = os.path.join(folder, "entry.txt")
            with open(destination, "w", encoding="utf-8") as stream:
                stream.write(line + "\n")
            return destination
        except OSError as exc:  # try the next location
            errors.append(str(exc))
    raise OSError("; ".join(errors))


if __name__ == "__main__":
    excuse = compose()
    path = emit(excuse)
    print(excuse)
    print(f"[{len(excuse)}/{MAX_CHARS} chars -> {path}]")
