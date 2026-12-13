import os

LINE = "399 of the 400 config lines are just me documenting that the printer was already broken before Hello World touched it."

def main():
    # Gate: exactly one line, 1-300 UTF-8 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 300, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {entry_path}: {LINE}")

if __name__ == "__main__":
    main()
