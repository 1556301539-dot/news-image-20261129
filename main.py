"""Copy entry.png to the output directory (news-image-20261129).
Verifies the SHA-256 recorded at build time; exits 1 on any problem.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT, "entry.png")
EXPECTED = "cd79a0126185978e5df2c917cffc71d0c6942a0726dbe06fe1589a76c93ff52c"

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def fail(msg):
    print("error: " + msg, file=sys.stderr)
    return 1

def main():
    if not os.path.isfile(SRC):
        return fail("entry.png missing beside main.py")
    if sha256_of(SRC) != EXPECTED:
        return fail("entry.png SHA-256 mismatch")
    os.makedirs(OUT, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if sha256_of(DST) != EXPECTED:
        return fail("output SHA-256 mismatch")
    return 0

if __name__ == "__main__":
    sys.exit(main())
