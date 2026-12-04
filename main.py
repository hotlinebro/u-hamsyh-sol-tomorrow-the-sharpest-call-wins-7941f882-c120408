import os

ENTRY = (
    "Tomorrow SOL closes in the $68-$70 range, as buyers defend the $65 "
    "zone after the $62.35 capitulation wick and dip demand absorbs "
    "selling into $70 resistance. The call fails if SOL closes below "
    "$62.35 tomorrow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
