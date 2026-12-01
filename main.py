"""Release Notes From Real Life: a changelog for the 3 a.m. wake-up."""
import os, sys
ENTRY = "v1.0.4: Patched the 3 a.m. wake-up to arrive at 3:00 sharp; the staring-at-the-ceiling module remains fully supported."
MAX_LEN = 160
VERSION_PREFIX = "v1.0.4:"
SUBJECT_WORDS = ("3 a.m.", "staring-at-the-ceiling")
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("release note is blank")
    if len(line) > MAX_LEN: reject(f"release note runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("release note carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("release note is not encodable as UTF-8")
def validate_subject(line):
    if not line.startswith(VERSION_PREFIX): reject(f"release note must open with {VERSION_PREFIX}")
    for word in SUBJECT_WORDS:
        if word not in line: reject(f"release note must keep the phrase {word}")
def validate_punchline(line):
    if not line.endswith("fully supported."): reject("release note must close on fully supported.")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_punchline(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path)
    confirm(path)
if __name__ == "__main__":
    main()
