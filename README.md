# Factorial dominance: programs

Programs for the paper *The dominance game on dominant permutations* by Madjid Mirzavaziri and Daniel Yaqubi.

All theorems in the paper are proved by hand; these programs produce the tables and check the conjectures.

| Script | Purpose |
|---|---|
| `distances.py M` | Positions with at most M digits: uniqueness of the terminal position, distribution of shortest-game lengths (Table 1), longest-game lengths. |
| `longest_top.py q M` | Longest game from `(m, m-1, ..., m-q+1, 0, ..., 0)` for m ≤ M (Table 2). |
| `height_top.py` | Compares the capped longest game with the Greene–Kleitman height for the positions of Table 2. |
| `height_all.py` | Checks the height conjecture for all positions with m ≤ 9. |
| `two_player.py` | Interval check and outcomes of the two-player game from the greedy top position. |
| `rank_check.py` | Verifies the Catalan ranking formula for m ≤ 8. |

Python 3, no external packages. Example: `python3 distances.py 9`.
