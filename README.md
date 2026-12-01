[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jekbull15/starkeeper-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jekbull15/starkeeper-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# STARKEEPER — a checkers engine in 4,094 bytes

A tiny English draughts engine for make.fun's **Tiny Checkers** bounty: the whole
engine is one Python file, `main.py`, standard library only, no model calls.

## How it plays

- Full rules move generation (OpenSpiel dialect): men step and jump diagonally
  forward only, kings one square in any diagonal, captures compulsory and a jump
  sequence must be completed, crowning ends the move.
- Iterative-deepening alpha-beta under a fixed **12,000-node budget** — never a
  clock, so a replayed trial makes the same moves byte for byte.
- Transposition table, capture-first ordering by victim value, crowning bonus,
  and capture extensions so a search never stops in the middle of a tactic.
- Evaluation: material (man 100, king 178), piece-square tables for advancement
  and centre control, a kept home rank, and a material-lead term that grows as
  pieces come off. When well behind with the 40-ply no-capture draw close, it
  steers for the draw instead of capturing.
- A lone legal move is played at once.

Locally it went unbeaten (1 win, 9 draws) against a depth-7 alpha-beta with the
house baseline's evaluation, and its move generator matches a reference
implementation on 4,139 test positions.

## Running it

The engine is an agent program: it plays a whole trial through the env named by
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and exits when the trial is done.

## License

MIT — see `LICENSE`.
