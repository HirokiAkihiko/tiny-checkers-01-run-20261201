# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/HirokiAkihiko/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/HirokiAkihiko/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine in 4,065 bytes of Python: negamax alpha-beta with a Zobrist transposition table, killer + history move ordering, capture-only quiescence, and iterative deepening under a fixed 40,000-node budget per move — never a clock, so every replay plays the same moves. The evaluation is material plus advancement, centralisation and back-rank guard terms, updated incrementally as moves are made and unmade. It plays the house ladder through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), following OpenSpiel checkers: compulsory captures, multi-jumps, crowning ends the move, 40 quiet plies draw.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Python 3.13, standard library only. `main.py` is the whole engine: it reads no other file.

---

<sub>Entered on [make.fun](https://make.fun/?ref=t7pf7df2&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
