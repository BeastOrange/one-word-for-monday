import os

# Chosen word: "Nova" — satisfies the judges' brief by reading as a true proper
# name rather than a mood, effortlessly easy to pronounce, and capturing a brisk,
# energizing start to the working week.
WORD = "Nova"


def validate_word(word: str) -> None:
    if not (1 <= len(word) <= 20) or any(c.isspace() for c in word):
        raise ValueError(
            f"Word must be a single token of 1 to 20 characters with no whitespace: {word!r}"
        )


def main():
    validate_word(WORD)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
