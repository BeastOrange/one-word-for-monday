import os


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.environ.get("OUTPUT_DIR", "/output") + "/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("Nova")


if __name__ == "__main__":
    main()
