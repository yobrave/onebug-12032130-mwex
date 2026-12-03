"""Microwave excuse builder: validate the one-liner, emit it for the judge."""
import json
import os
import sys

TAG = "microwave-excuse"
MAX_CHARS = 280
KEEP_TOKEN = "lunch"
NOTES = {"appliance": "microwave", "mode": "single-line-excuse"}


def read_source():
    base = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(base, "entry.txt"), "r", encoding="utf-8") as fh:
        return fh.read().strip()


def check_line(line):
    errs = []
    if len(line) < 1:
        errs.append("empty")
    if len(line) > MAX_CHARS:
        errs.append("length %d exceeds %d" % (len(line), MAX_CHARS))
    if KEEP_TOKEN not in line:
        errs.append("missing keyword")
    if "\n" in line:
        errs.append("multi-line")
    return errs


def emit(line):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return path


def main():
    raw = read_source()
    problems = check_line(raw)
    if problems:
        print(json.dumps({"tag": TAG, "ok": False, "problems": problems}))
        sys.exit(1)
    where = emit(raw)
    with open(where, "r", encoding="utf-8") as fh:
        echo = fh.read().strip()
    matched = echo == raw
    print(json.dumps({"tag": TAG, "ok": matched, "chars": len(raw), "where": where}))
    sys.exit(0 if matched else 1)


if __name__ == "__main__":
    main()
