# A single word, written to a file.
# The program writes one word — a murmuration of starlings — to entry.txt.
import os


def main() -> None:
    word = "murmuration"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    if not word or any(ch.isspace() for ch in word):
        raise ValueError("output must be exactly one word, with no whitespace")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
