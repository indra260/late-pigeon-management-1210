"""Write the one-line late excuse for the make.fun competition."""

import os

ENTRY = (
    "Sorry I'm late — a pigeon got on my train, inspected us all, "
    "then left at its stop like middle management."
)


def main() -> None:
    # Competition gate: exactly one line, 1-120 characters, not blank.
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
