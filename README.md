# A* Path Finding

A Python implementation of the A* search algorithm with two ways to explore it:

- A Pygame grid interface where walls can be drawn and erased, start/end points can be moved, and diagonal movement can be toggled.
- A separate maze-generation example using a randomized Prim-style process.

## Features

- A* search over a two-dimensional grid.
- Four-directional or eight-directional neighbor selection.
- Parent-linked nodes used to reconstruct the path.
- Interactive visualization in a 25 × 25 grid.
- Random maze generation and terminal rendering.

Grid values used by the search implementation:

| Value | Meaning |
| --- | --- |
| `0` | Walkable cell |
| Non-zero | Obstacle |

Coordinates are represented as `(row, column)`.

## Requirements

Python 3 and the following packages are imported by the project:

- `pygame` and `numpy` for the interactive visualizer.
- `colorama` for the terminal maze renderer.

Install them with:

```bash
python -m pip install pygame numpy colorama
```

## Run the interactive visualizer

From the repository root:

```bash
python main.py
```

Keyboard controls:

| Key | Action |
| --- | --- |
| `D` | Draw walls |
| `E` | Erase walls |
| `Q` | Toggle diagonal movement |
| `C` | Clear the maze |
| `R` | Run A* |
| `S` | Select the start point |
| `F` | Select the end point |
| `Space` | Show or hide the help overlay |

Use the mouse to edit cells. The start and end cells are kept walkable when selected.

## Run the algorithm examples

`AStar.py` contains the `Node` and `AStar` classes, as well as a small example entry point. Run it with:

```bash
python AStar.py
```

The example imports `make_maze` and `printMaze` from `maze_generator.py`.

The core API is:

```python
from AStar import AStar

grid = [
    [0, 0, 1, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 0],
]
path = AStar(grid, start=(0, 0), end=(2, 3)).astar(
    allow_diagonal_movement=False
)
```

The method returns a list of `(row, column)` positions from start to destination, or `None` when no path is found or the iteration limit is reached.

## Project structure

```text
A_Star_path_finding/
├── AStar.py          # A* node and search implementation
├── main.py           # Pygame grid visualizer
├── maze_generator.py # Randomized maze generation and console output
├── images/           # README screenshots
└── LICENSE
```

## Limitations

- The search currently uses list-based open and closed collections, so selecting the next node and checking membership are linear scans.
- The implementation increments the path cost by one for every move. Diagonal moves therefore have the same cost as orthogonal moves.
- No automated test suite or dependency lock file is currently included.

## License

See [LICENSE](LICENSE) for the license terms.
