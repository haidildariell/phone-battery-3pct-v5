import os

LINE = (
    "You carried a 10,000mAh power bank all day, empty since Tuesday: "
    "I'm at 3% \u2014 your backup plan needs a backup plan."
)


def write_entry(target_dir, make_dir=False):
    if make_dir:
        os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(out_dir, make_dir=True)
    except OSError:
        pass
    try:
        write_entry(os.path.dirname(os.path.abspath(__file__)))
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
