# The strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/rizqi007/makefun-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/rizqi007/makefun-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single 3,821-byte Python file: negamax alpha-beta with iterative deepening to a fixed node budget, quiescence through forced captures, a transposition table, history heuristic and move ordering, and a material plus piece-square evaluation. It plays up to 24 games per trial against the house ladder through the env at `MAKEFUN_ENV_URL`, searching a fixed number of nodes per move (never a clock) so replays play the same moves. See the [competition page](https://make.fun/bounty/tiny-checkers-01-run-20261201) for the rules.
