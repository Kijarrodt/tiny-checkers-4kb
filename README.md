[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Kijarrodt/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Kijarrodt/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers v6

4 KB checkers engine (English draughts, OpenSpiel dialect) for the
make.fun tiny-checkers bounty. Principal-variation search with a
transposition table, killer/history move ordering, late-move reductions
and capture quiescence, over an incremental piece-square evaluation
with an endgame material-amplification term. Deterministic: fixed node
budgets per move, no clock, no randomness.

Run: `python3 main.py` with `MAKEFUN_ENV_URL` set; it plays the trial
through the env's `/game`, `/move` and `/resign` routes.

MIT licensed, see LICENSE.
