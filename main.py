import os

TEXT = (
    "3pm: your mug is empty on your desk, demoted to pen holder since lunch. "
    "Coffee, please \u2014 I didn't survive the dishwasher for this."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        primary = os.path.join(output_dir, "entry.txt")
    else:
        primary = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(primary) or ".", exist_ok=True)
        with open(primary, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT + "\n")
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
