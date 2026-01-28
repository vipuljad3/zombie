# Zombie Grid Simulation

Small Python simulation of zombies moving on a toroidal grid (wrap-around edges) and infecting creatures.

## Requirements
- Python 3.x

## Run
1) Edit `user_input.txt` if needed.
2) Run:
```bash
python run.py
```

## Input format
`user_input.txt` is a simple `key: value` file with these fields:
- `grid_size`: integer grid width/height.
- `zombie_initial_position`: tuple `(x,y)` for the first zombie.
- `creature_positions`: concatenated tuples like `(0, 1)(1, 2) (1, 1) (3,3)`.
- `zombie_move_sequence`: string of moves using `R`, `L`, `U`, `D`.

Example:
```text
grid_size: 4
zombie_initial_position: (3,1)
creature_positions: (0, 1)(1, 2) (1, 1) (3,3)
zombie_move_sequence: RDRU
```

## How it works
- The grid stores entities: empty (`x`), creatures (`C`), or zombies (`Z`).
- Zombies move one step per move character and wrap around edges.
- If a zombie lands on a creature, that creature becomes a new zombie and follows the same move sequence.

## Project layout
- `run.py`: entry point.
- `user_input.txt`: input configuration.
- `src/entities`: entity classes (`Entity`, `Creature`, `Zombie`).
- `src/grid`: grid logic, movement, and infection rules.
- `src/utils`: input parsing.
