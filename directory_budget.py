"""디렉터리의 전체 바이트와 파일 수 예산을 검사. / Check directory byte and file-count budgets."""

import argparse
from pathlib import Path

UNITS = {"": 1, "K": 1024, "M": 1024**2, "G": 1024**3}

def parse_size(value):
    value = value.strip().upper()
    suffix = value[-1] if value[-1:] in UNITS and not value[-1:].isdigit() else ""
    number = value[:-1] if suffix else value
    return int(float(number) * UNITS[suffix])

def measure(root):
    count = size = 0
    for path in Path(root).rglob("*"):
        if path.is_file():
            count += 1
            size += path.stat().st_size
    return {"files": count, "bytes": size}

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--max-files", type=int)
    parser.add_argument("--max-bytes", type=parse_size)
    args = parser.parse_args(argv)
    stats = measure(args.root)
    print(f"files={stats['files']} bytes={stats['bytes']}")
    failed = ((args.max_files is not None and stats["files"] > args.max_files) or
              (args.max_bytes is not None and stats["bytes"] > args.max_bytes))
    raise SystemExit(1 if failed else 0)

if __name__ == "__main__":
    main()
