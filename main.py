import os

LINE = (
    "Morning. The birds started at 4:47, the sprinklers at 4:55, "
    "and somehow I'm the villain for arriving exactly on time at 5:00."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
