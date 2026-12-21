import os
from itertools import groupby
from pathlib import Path

_SMALL_COUNTS = tuple(str(i) for i in range(1, 1024))


def rle(text):
    parts = []
    append = parts.append
    table = _SMALL_COUNTS
    table_len = len(table)
    for char, group in groupby(text):
        count = sum(1 for _ in group)
        append(char)
        append(table[count - 1] if count <= table_len else str(count))
    return "".join(parts)


def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    files = sorted(input_dir.glob("*.in"))
    if len(files) != 1:
        raise SystemExit(f"Se esperaba exactamente un .in en {input_dir}, hay {len(files)}")
    src = files[0]
    text = src.read_text(encoding="ascii").rstrip("\r\n")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / f"{src.stem}.out").write_text(rle(text), encoding="ascii")


if __name__ == "__main__":
    main()
