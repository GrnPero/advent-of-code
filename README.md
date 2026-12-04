# Advent of Code Solutions

My solutions to [Advent of Code](https://adventofcode.com/) puzzles, in Python.

## Usage

Run all commands from the repo root.

Create a new day (makes `y2026/day05.py`, `input05.txt` and `example05.txt`):

```bash
python tools/generate_day.py 2026 5
```

Paste your puzzle input into `input05.txt` (and the example into `example05.txt`), then run:

```bash
python -m y2026.day05
```

To run against the example instead, use `read_input(5, example=True)` in the day file.

## Layout

```
tools/   scripts you run (day generator)
utils/   shared code imported by solutions (read_input)
yYYYY/   solutions and inputs for each year
```

Puzzle inputs are git-ignored and not committed.
