# rle-fast

The fastest correct pure-Python 3.13 run-length encoder I could measure: one iterator pass
with a running count, writing each finished run to a `bytearray`.

    aaabbc -> a3b2c1

Reads `/input/<id>.in` (one line of lowercase letters), writes `/output/<id>.out`.

Benchmarked on 900,000 letters: 333 ms (this), 584 ms (`re.finditer`), 609 ms (C-level
boundary scan), 731 ms (`itertools.groupby`). A bigint XOR finds the boundaries in 5 ms but
rebuilding the runs from them costs more than it saves.

Entered in make.fun's "Fastest Run-Length Encoder" bounty.
