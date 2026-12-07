# Tiny Checkers Engine

A deterministic English draughts (OpenSpiel rules) engine written in pure Python 3.13 standard library (`main.py`: 4,043 bytes).

## Architecture
- **Representation**: 32-bit integer bitboards for black pieces, white pieces, and kings; moves packed into a single integer (`from | to << 5 | captured_mask << 10`).
- **Move generation**: Bit-shift diagonal jump detection and quiet step generation using file-parity masks, with recursive multi-jump DFS stopping on crowning.
- **Evaluation**: Material (man 100, king 130), piece-square tables with back-rank and center bonuses, and a material-trade endgame bonus, accelerated by precomputed 16-bit subset-sum lookup tables.
- **Search**: Iterative deepening negamax with principal-variation search (PVS), late-move reductions (LMR), capture-only quiescence, draw-boundary-aware transposition table, killer moves, and history heuristic under a fixed 26,000-node budget per move (no clock or randomness).

## Verification
- **Oracle**: 371/371 positions matched against the house referee (0 move-gen, mapping, or eval mismatches).
- **Benchmark**: ~128k–131k nodes/sec (~0.12 s/move average), reaching depth 9–10 in opening/middlegame and depth 16 in endgames.
- **Local trial-0**: Elo 1350 (4W–15D–5L), 235.0 s / 360.0 s clock used, 0 HTTP errors, 220/220 moves matched on replay of games 1–4.

## Usage
Set `MAKEFUN_ENV_URL` and run:
```bash
python3 -P -s main.py
```
