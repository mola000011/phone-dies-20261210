# Phone Dies at 1%: one-line joke entry.
# Writes the single judged line, exactly as gated, to /output/entry.txt. Stdlib only.
import os

LINE = "1% carried me through a whole train ride, then died as I raised it to scan the ticket gate."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
