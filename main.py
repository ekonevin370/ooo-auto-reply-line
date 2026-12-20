"""Write a one-line out-of-office auto-reply to /output/entry.txt."""

import os

ENTRY = (
    "Out of office until Monday. For urgent matters, please panic "
    "in an orderly fashion and I'll review the panic in chronological order."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Local test fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
