"""Report, per input line, whether its brackets are balanced and nested.

Only the six characters ( ) [ ] { } count; every other byte is ignored.
A line ends at an LF and nowhere else, so the scan runs over the raw bytes
and treats LF as the only line separator. The stack is a plain list, so
nests thousands deep need no recursion.
"""
import os
import re

TOKEN = re.compile(rb"[()\[\]{}\n]")
CLOSER = {40: 41, 91: 93, 123: 125}  # ( -> )  [ -> ]  { -> }


def verdicts(data):
    out = []
    stack = []
    ok = True
    for match in TOKEN.finditer(data):
        ch = match.group()[0]
        if ch == 10:  # LF ends the line
            out.append(b"true\n" if ok and not stack else b"false\n")
            stack = []
            ok = True
        elif ch in CLOSER:
            stack.append(CLOSER[ch])
        elif stack and stack[-1] == ch:
            stack.pop()
        else:
            ok = False
    if data and not data.endswith(b"\n"):
        out.append(b"true\n" if ok and not stack else b"false\n")
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(verdicts(data))


if __name__ == "__main__":
    main()
