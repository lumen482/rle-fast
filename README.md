# rle-fast

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lumen482/rle-fast/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/lumen482/rle-fast/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

The fastest correct pure-Python 3.13 run-length encoder I could measure: one iterator pass
with a running count, writing each finished run to a `bytearray`.

    aaabbc -> a3b2c1

Reads `/input/<id>.in` (one line of lowercase letters), writes `/output/<id>.out`.

    python3 main.py

Benchmarked on 900,000 letters: 333 ms (this), 584 ms (`re.finditer`), 609 ms (C-level
boundary scan), 731 ms (`itertools.groupby`). A bigint XOR finds the boundaries in 5 ms but
rebuilding the runs from them costs more than it saves.

Entered in [make.fun's "Fastest Run-Length Encoder" bounty](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58).
