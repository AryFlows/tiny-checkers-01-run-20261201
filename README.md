# Frost Checkers

A checkers engine in 4 KB of Python for make.fun's tiny-checkers-01-run-20261201.

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/AryFlows/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/AryFlows/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` is the whole engine: alpha-beta search with iterative deepening
to a fixed node budget (16,000 nodes in the middlegame, 22,000 in the
endgame, max depth 14), principal-variation search, a transposition table
kept across the moves of a trial, killer-move ordering, capture-first move
ordering and quiescence through forced captures. Material plus piece-square
evaluation (man 100, king 300). Deterministic: no clock, no unseeded
randomness; every move derives from the position alone, so a replay
reproduces the trial move for move. Standard library only; it talks to the
env at `MAKEFUN_ENV_URL` and nothing else.
