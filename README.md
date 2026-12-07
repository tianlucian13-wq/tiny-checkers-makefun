# Tiny Checkers Engine

Bitboard alpha-beta checkers engine (English draughts, OpenSpiel rules) in <= 4,096 bytes of Python 3.13 stdlib.

Features:
- 32-bit bitboard representation with precomputed jump tables and bitwise step/capture detection
- Iterative deepening negamax PVS with transposition table, capture quiescence, killer moves, and history ordering
- Fixed node budget per move for deterministic replay
