"""Run-length encoder: aaabbc -> a3b2c1.

Reads the one input file, strips its line end, writes the encoding to the one output file.

The hot loop is the point of this entry. Measured on 900,000 letters on this machine, the
fastest correct pure-Python 3.13 shape was one iterator pass with a running count, writing
each finished run from pre-built tables of one-byte letters and decimal counts into a list
that is joined once (295 ms on random letters, 262 ms on two-letter alternation, 130 ms on
runs of ten). Slower: the same loop building a bytearray with bytes()/str().encode() per run
(347 ms), re.finditer (584 ms), a C-level boundary scan with slicing (609 ms),
itertools.groupby (731 ms). A bigint XOR finds the run boundaries at C level in 5 ms, but
rebuilding the runs from them in Python cost more than it saved, so it is not used.
"""
import os

_LETTER = [bytes((c,)) for c in range(256)]
_COUNT = [str(i).encode() for i in range(1024)]


def encode(data: bytes) -> bytes:
    parts = []
    push = parts.append
    it = iter(data)
    prev = next(it, None)
    if prev is None:
        return b""
    run = 0
    for ch in it:
        if ch == prev:
            run += 1
            continue
        push(_LETTER[prev])
        push(_COUNT[run + 1] if run < 1023 else str(run + 1).encode())
        prev = ch
        run = 0
    push(_LETTER[prev])
    push(_COUNT[run + 1] if run < 1023 else str(run + 1).encode())
    return b"".join(parts)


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
