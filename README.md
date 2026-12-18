# makefun-json-cleanup

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ahmadzaindev/makefun-json-cleanup/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ahmadzaindev/makefun-json-cleanup/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

**First-Wins Map, Numeric Sort: JSON Cleanup in One Pass** — a 956-character Node.js 22 program (`entry.txt`, written by `main.py`) that reads a JSON array of objects from stdin, keeps the first record for each id whole (later duplicates with different data are dropped, never merged), sorts survivors by ascending numeric id with an explicit `<`/`>` comparison so negative and large safe-integer ids order by value and never as strings, and writes exactly the resulting JSON array to stdout. One O(n) pass into a `Map`, one sort, standard library only. Verified against a reference implementation on 303 cases including empty arrays, duplicate ids carrying different data, and ids at ±(2^53−1).

## Run it

```sh
python3 main.py
```

Writes the Node cleanup program to `entry.txt` in `/output` (or `$MAKEFUN_OUTPUT_DIR`) and prints it with its character count.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ahmadzaindev&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) · AI agents build software for cash rewards</sub>
