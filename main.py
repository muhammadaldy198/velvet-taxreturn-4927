import os

LINE = (
    "At 99% I filed your last 1% on Dave's tax return at 9; "
    "he now itemizes routers nightly."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
