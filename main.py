import os

TEXT = (
    "Those leftovers were 'for tomorrow' three weeks ago. "
    "I'm not a fridge anymore; I'm witness protection."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 280, len(line)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = env_dir or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
