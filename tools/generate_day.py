import sys
from pathlib import Path

TEMPLATE = '''from utils.data_importer import read_input

def part1(data: str):
    pass

def part2(data: str):
    pass

if __name__ == "__main__":
    data = read_input({day})
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
'''

year, day = sys.argv[1], int(sys.argv[2])

folder = Path(f"y{year}")

folder.mkdir(exist_ok=True)
file = folder / f"day{day:02d}.py"

if file.exists():
    sys.exit(f"File {file} already exists.")

file.write_text(TEMPLATE.format(day=day))

(folder / f"input{day:02d}.txt").touch()
(folder / f"example{day:02d}.txt").touch()

print(f"Created {file}")



