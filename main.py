"""Run-length encoder: aaabbc -> a3b2c1.

Reads the one input file, strips its line end, writes the encoding to the one output file.

The hot loop is the point of this entry. Measured on 900,000 letters on this machine, the
fastest correct pure-Python 3.13 shape was one iterator pass with a running count, appending
each finished run to a bytearray (333 ms). Slower: a C-level boundary scan with slicing
(609 ms), re.finditer (584 ms), itertools.groupby (731 ms). A bigint XOR finds the run
boundaries at C level in 5 ms, but rebuilding the runs from them in Python cost more than it
saved (350 ms or worse), so it is not used.
"""
import os


def encode(data: bytes) -> bytearray:
    out = bytearray()
    it = iter(data)
    prev = next(it, None)
    if prev is None:
        return out
    run = 0
    for ch in it:
        if ch == prev:
            run += 1
            continue
        out += bytes((prev,))
        out += str(run + 1).encode()
        prev = ch
        run = 0
    out += bytes((prev,))
    out += str(run + 1).encode()
    return out


def main() -> None:
    src = os.environ.get("INPUT_DIR", "/input")
    dst = os.environ.get("OUTPUT_DIR", "/output")
    in_name = os.listdir(src)[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(src, in_name), "rb") as f:
        data = f.read()
    if data.endswith(b"\n"):
        data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
    with open(os.path.join(dst, stem + ".out"), "wb") as f:
        f.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
