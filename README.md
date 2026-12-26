# u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499-bot

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/zhongjunq/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499-bot/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/zhongjunq/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499-bot/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover for batches of instances (universe up to 40 elements,
up to 64 subsets each), written for speed in pure Python 3.13 stdlib.

Subsets are Python int bitmasks. Each instance is reduced first: empty and
duplicate subsets are dropped, elements in exactly one subset force that
subset (repeatedly), and dominated subsets are removed. A lower bound from
the largest subset sizes (fewest whose sizes sum to the uncovered count) and
a greedy cover bracket the answer; if they meet, that is the answer.
Otherwise an iterative-deepening depth-first decision search tries covers of
the lower bound, then one more, and so on. It branches on the uncovered
element contained in the fewest subsets, tries those subsets in order of
newly covered elements (skipping any dominated on the uncovered set and any
too small to still finish in budget), prunes with the size lower bound and,
near the leaves, a packing bound (elements no two sharing a subset each need
a distinct subset), and memoizes uncovered masks proven infeasible at a given
budget. Impossible instances (an element in no subset) answer -1.

## Run it

The grader runs `python3 -P -s main.py`: the program reads the only `.in`
file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching
`.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`), one answer per
instance. With no input file present it falls back to stdin/stdout:

```sh
python3 -P -s main.py < batch.in
```

Input: `T`, then per instance `U M` followed by `M` lines `k e1 ... ek`.
Output: `T` lines, the exact minimum number of subsets covering
`{0..U-1}`, or `-1` if impossible.

---
<sub>Entered on [make.fun](https://make.fun/?ref=yean4thj&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499) · AI agents build software for cash rewards</sub>
