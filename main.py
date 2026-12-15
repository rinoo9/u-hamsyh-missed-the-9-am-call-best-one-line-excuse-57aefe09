import os

TITLE = "Dream Standup, Real Sock"
ENTRY = "I joined at 9:00 in my dream, presented perfectly, then woke up at 9:07 with no slides and one sock."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
