from pathlib import Path
import inspect

def read_input(day: int, example: bool = False) -> str:
    # Read inputXX.txt (or exampleXX.txt) from the calling file's folder.
    caller = Path(inspect.stack()[1].filename)
    name = f"{'example' if example else 'input'}{day:02d}.txt"
    return (caller.parent / name).read_text().rstrip("\n")