import os

CALL = "AI stocks win the next 12 months against Bitcoin:"
WHY = "every AI answer on Earth pays a toll to someone's GPU,"
PUNCH = "and nobody pays Bitcoin anything."


def main():
    line = " ".join([CALL, WHY, PUNCH])
    assert 1 <= len(line) <= 180
    assert "AI stocks" in line and "Bitcoin" in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
